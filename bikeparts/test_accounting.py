import frappe
from frappe.tests import IntegrationTestCase
from frappe.desk.query_report import run as run_report
from frappe.utils import today
from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry
from erpnext.accounts.doctype.opening_invoice_creation_tool.opening_invoice_creation_tool import (
	get_temporary_opening_account,
)

from bikeparts.customers import register_customer
from bikeparts.dashboard import invoice_totals
from bikeparts.navigation import get_tiles
from bikeparts.suppliers import register_supplier


class TestShopAccounts(IntegrationTestCase):
	def test_opening_balances(self):
		company = frappe.get_doc("Company", frappe.db.get_single_value("Shop Settings", "company"))
		clearing = get_temporary_opening_account(company.name)
		before = invoice_totals()
		entry = frappe.new_doc("Journal Entry")
		entry.update(dict(company=company.name, voucher_type="Opening Entry", posting_date=today()))
		for account, debit, credit in (
			(company.default_cash_account, 300, 0),
			(company.default_bank_account, 700, 0),
			(clearing, 0, 1000),
		):
			entry.append("accounts", dict(account=account, debit_in_account_currency=debit,
				credit_in_account_currency=credit))
		entry.insert().submit()
		self.assertEqual(entry.is_opening, "Yes")
		after = invoice_totals()
		for key, account, change in (
			("cash", company.default_cash_account, 300), ("bank", company.default_bank_account, 700)
		):
			self.assertIn(account, after[key]["filters"]["account"])
			self.assertAlmostEqual(after[key]["amount"] - before[key]["amount"], change)

		def ledger(doc):
			return frappe.get_all("GL Entry", filters=dict(voucher_type=doc.doctype, voucher_no=doc.name,
				is_cancelled=0), fields=["account", "debit", "credit", "party"])

		self.assertCountEqual([(r.account, r.debit - r.credit) for r in ledger(entry)], [
			(company.default_cash_account, 300), (company.default_bank_account, 700), (clearing, -1000)])

		tag = frappe.generate_hash(length=8)
		customer = register_customer(f"Opening Customer {tag}", "retail")
		supplier = register_supplier(f"Opening Supplier {tag}")
		for kind, party, account, signed_balance in (
			("Sales", customer, company.default_receivable_account, 250),
			("Purchase", supplier, company.default_payable_account, -400),
		):
			with self.subTest(kind=kind):
				tool = frappe.get_single("Opening Invoice Creation Tool")
				tool.update(dict(company=company.name, invoice_type=kind, create_missing_party=0,
					invoices=[dict(party=party, posting_date=today(), due_date=today(),
						outstanding_amount=abs(signed_balance))]))
				names = tool.make_invoices()
				self.assertEqual(len(names), 1)
				bill = frappe.get_doc(f"{kind} Invoice", names[0])
				self.assertEqual((bill.docstatus, bill.is_opening, bill.outstanding_amount),
					(1, "Yes", abs(signed_balance)))
				self.assertCountEqual([(r.account, r.debit - r.credit) for r in ledger(bill)],
					[(account, signed_balance), (clearing, -signed_balance)])
				self.assertEqual([r.party for r in ledger(bill) if r.account == account], [party])

	def test_accountant_settles_party_bills(self):
		company = frappe.get_doc("Company", frappe.db.get_single_value("Shop Settings", "company"))
		tag = frappe.generate_hash(length=8)
		customer = register_customer(f"Payment Customer {tag}", "retail")
		supplier = register_supplier(f"Payment Supplier {tag}")
		user = frappe.get_doc(doctype="User", email=f"payment-{tag}@example.invalid",
			first_name="Payment Test", user_type="System User", send_welcome_email=0,
			roles=[{"role": "Accountant"}]).insert()
		self.addCleanup(frappe.set_user, "Administrator")
		for kind, party, mode, funds, direction in (
			("Sales", customer, "Cash", company.default_cash_account, 1),
			("Purchase", supplier, "Bank Transfer", company.default_bank_account, -1),
		):
			key = "receivables" if kind == "Sales" else "payables"
			frappe.set_user(user.name)
			before = invoice_totals()
			frappe.set_user("Administrator")
			tool = frappe.get_single("Opening Invoice Creation Tool")
			tool.update(dict(company=company.name, invoice_type=kind, create_missing_party=0,
				invoices=[dict(party=party, outstanding_amount=300)]))
			[bill] = tool.make_invoices()
			frappe.set_user(user.name)
			after = invoice_totals()
			self.assertEqual(after["rows"], before["rows"])
			self.assertFalse(frappe.get_list(f"{kind} Invoice", filters={**after["filters"], "name": bill}))
			before = before[key]["amount"]
			self.assertAlmostEqual(after[key]["amount"], before + 300)
			for amount, remaining in ((100, 200), (200, 0)):
				payment = get_payment_entry(f"{kind} Invoice", bill, bank_account=funds)
				payment.mode_of_payment = mode
				payment.paid_amount = payment.received_amount = amount
				payment.references[0].allocated_amount = amount
				payment.reference_no = tag
				payment.reference_date = today()
				payment.insert().submit()
				self.assertEqual(frappe.db.get_value(f"{kind} Invoice", bill, "outstanding_amount"), remaining)
				self.assertAlmostEqual(invoice_totals()[key]["amount"], before + remaining)
				rows = frappe.get_all("GL Entry", filters=dict(voucher_type="Payment Entry",
					voucher_no=payment.name, is_cancelled=0), fields=["account", "party", "debit", "credit"])
				self.assertEqual([r.debit - r.credit for r in rows if r.account == funds], [direction * amount])
				self.assertEqual([r.debit - r.credit for r in rows if r.party == party], [-direction * amount])

			money = next(tile for tile in get_tiles() if tile["id"] == "money")
			self.assertEqual(money["company"], company.name)
			self.assertIn(funds, [account.name for account in money["accounts"]])
			result = run_report("General Ledger", filters=dict(company=money["company"], account=[funds],
				from_date=today(), to_date=today()), ignore_prepared_report=True)
			entries = [row for row in result["result"] if row.get("voucher_no")]
			self.assertTrue(all(row.get("account") == funds for row in entries))
			self.assertEqual([row["debit"] - row["credit"] for row in entries
				if row["voucher_no"] == payment.name], [direction * amount])

	def test_company_and_payment_accounts(self):
		company = frappe.get_doc("Company", frappe.db.get_single_value("Shop Settings", "company"))

		def check_account(name, account_type):
			self.assertTrue(name, f"Missing {account_type} account for {company.name}")
			account = frappe.get_doc("Account", name)
			self.assertEqual(account.company, company.name)
			self.assertEqual(account.account_type, account_type)
			self.assertFalse(account.is_group)
			self.assertFalse(account.disabled)

		check_account(company.default_receivable_account, "Receivable")
		check_account(company.default_payable_account, "Payable")
		mappings = {}
		for mode in ("Cash", "Bank Transfer", "bKash", "Nagad"):
			with self.subTest(mode=mode):
				payment = frappe.get_doc("Mode of Payment", mode)
				self.assertTrue(payment.enabled)
				accounts = [row.default_account for row in payment.accounts if row.company == company.name]
				self.assertEqual(len(accounts), 1)
				check_account(accounts[0], "Cash" if mode == "Cash" else "Bank")
				mappings[mode] = accounts[0]

		self.assertEqual(mappings.get("Cash"), company.default_cash_account)
		self.assertEqual(mappings.get("Bank Transfer"), company.default_bank_account)
		self.assertEqual(len(set(mappings.values())), 4)
