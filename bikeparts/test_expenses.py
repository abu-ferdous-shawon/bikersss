import frappe
from frappe.tests import IntegrationTestCase
from frappe.desk.query_report import run as run_report
from frappe.utils import today

from bikeparts.bikeparts.doctype.shop_expense.shop_expense import category_group
from bikeparts.dashboard import invoice_totals
from bikeparts.shop_roles import ACCOUNTANT, CASHIER, MANAGER


class TestShopExpenses(IntegrationTestCase):
	def test_expense_approval_and_reversal(self):
		company = frappe.db.get_single_value("Shop Settings", "company")
		category = frappe.db.get_value("Account", {"company": company, "account_name": "Shop Rent"})
		key = frappe.generate_hash(length=8)
		users = {}
		for role in (ACCOUNTANT, MANAGER, CASHIER):
			users[role] = frappe.get_doc(doctype="User", email=f"expense-{role.split()[0]}-{key}@example.invalid",
				first_name="Expense test", send_welcome_email=0, roles=[{"role": role}]).insert().name
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(users[CASHIER])
		with self.assertRaises(frappe.PermissionError):
			category_group()
		self.assertFalse(frappe.has_permission("Shop Expense", "create"))
		for mode in ("Cash", "Bank Transfer", "bKash", "Nagad"):
			with self.subTest(mode=mode):
				frappe.set_user(users[ACCOUNTANT])
				funds = frappe.db.get_value("Mode of Payment Account", {"company": company, "parent": mode},
					"default_account")
				expense = frappe.get_doc(doctype="Shop Expense", posting_date=today(), description="Practice rent",
					category=funds, mode_of_payment=mode, amount=125)
				with self.assertRaises(frappe.ValidationError):
					expense.insert()
				expense.category = category
				expense.insert()
				self.assertFalse(expense.journal_entry)
				filters = dict(from_date=today(), to_date=today(), category=category)

				def reported_amount():
					result = run_report("Shop Expense Totals", filters=filters, ignore_prepared_report=True)
					return sum(row["amount"] for row in result["result"]
						if isinstance(row, dict) and row.get("category") == category)

				before = reported_amount()
				dashboard_before = invoice_totals()["expenses"]["amount"]
				with self.assertRaises(frappe.PermissionError):
					expense.submit()
				frappe.set_user(users[MANAGER])
				expense.reload().submit()
				voucher = frappe.get_doc("Journal Entry", expense.reload().journal_entry)
				self.assertEqual(voucher.docstatus, 1)
				self.assertEqual(reported_amount(), before + 125)
				self.assertEqual(invoice_totals()["expenses"]["amount"], dashboard_before + 125)
				rows = frappe.get_all("GL Entry", filters={"voucher_type": voucher.doctype, "voucher_no": voucher.name,
					"is_cancelled": 0}, fields=["account", "debit", "credit"])
				self.assertCountEqual([(row.account, row.debit - row.credit) for row in rows],
					[(category, 125), (funds, -125)])
				frappe.set_user("Administrator")
				expense.cancel()
				self.assertEqual(voucher.reload().docstatus, 2)
				self.assertEqual(reported_amount(), before)
				self.assertEqual(invoice_totals()["expenses"]["amount"], dashboard_before)
