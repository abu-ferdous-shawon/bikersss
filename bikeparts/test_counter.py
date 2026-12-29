from unittest.mock import patch
from io import BytesIO
from openpyxl import load_workbook
from pypdf import PdfReader
from frappe.desk.query_report import export_query, run as run_report
from frappe.utils.print_format import download_report_pdf
from erpnext.accounts.doctype.pos_closing_entry.pos_closing_entry import make_closing_entry_from_opening
import frappe
from erpnext.selling.page.point_of_sale.point_of_sale import create_opening_voucher
from erpnext.stock.doctype.stock_entry.stock_entry_utils import make_stock_entry
from frappe.tests import IntegrationTestCase
from frappe.utils import add_days, today

from bikeparts.catalog import add_product
from bikeparts.counter import cancel_bill, get_profile, past_sales
from bikeparts.customers import register_customer
from bikeparts.dashboard import invoice_totals
from bikeparts.pricing import save_product_prices
from bikeparts.returns import options, prepare
from bikeparts.inventory import damaged_warehouse
from bikeparts.setup import PROFILE, RETAIL, WALK_IN, WHOLESALE
from bikeparts.shop_roles import CASHIER


class TestCounter(IntegrationTestCase):
	def setUp(self):
		super().setUp()
		key = frappe.generate_hash(length=10)
		self.profile = frappe.copy_doc(frappe.get_doc("POS Profile", PROFILE))
		self.profile.set("applicable_for_users", [])
		self.profile.insert(set_name=f"M4 Counter {key}")
		counter_profile = patch("bikeparts.counter.PROFILE", self.profile.name)
		counter_profile.start()
		self.addCleanup(counter_profile.stop)
		self.item = add_product(f"M4-{key}", "Counter test part", "Products", "Nos", retail_price=100)
		save_product_prices(self.item, wholesale=80)
		make_stock_entry(item_code=self.item, qty=4, company=self.profile.company,
			to_warehouse=self.profile.warehouse, rate=40)
		self.cashier = frappe.get_doc(
			doctype="User", email=f"counter-{key}@example.invalid", first_name="Counter Test",
			send_welcome_email=0, roles=[{"role": CASHIER}],
		).insert().name
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(self.cashier)
		create_opening_voucher(self.profile.name, self.profile.company, [{"mode_of_payment": "Cash", "opening_amount": 50}])

	def bill(self, rate=100, cash=40, mobile=60, customer=WALK_IN):
		doc = frappe.get_doc(
			doctype="Sales Invoice", company=self.profile.company, pos_profile=self.profile.name,
			customer=customer, is_pos=1, update_stock=1, is_created_using_pos=1,
			posting_date=today(), due_date=today(), currency="BDT", selling_price_list=RETAIL,
			items=[{"item_code": self.item, "qty": 1, "rate": rate, "price_list_rate": 100,
			        "warehouse": self.profile.warehouse}],
		)
		doc.set_missing_values()
		for payment in doc.payments:
			payment.amount = {"Cash": cash, "bKash": mobile}.get(payment.mode_of_payment, 0)
		return doc.insert()

	def test_dashboard_stock_value(self):
		frappe.set_user("Administrator")
		before = invoice_totals()["stock_value"]["amount"]
		frappe.set_user(self.cashier)
		bill = self.bill().submit()
		frappe.set_user("Administrator")
		change = frappe.db.get_value("Stock Ledger Entry", {"voucher_no": bill.name}, "stock_value_difference")
		self.assertAlmostEqual(change, -40)
		for period in ("Today", "Month", "Year"):
			self.assertAlmostEqual(invoice_totals(period)["stock_value"]["amount"], before + change)

	def test_dashboard_gross_profit(self):
		frappe.set_user("Administrator")
		before = invoice_totals()["gross_profit"]["amount"]
		frappe.set_user(self.cashier)
		self.bill().submit()
		with self.assertRaises(frappe.PermissionError):
			invoice_totals()
		frappe.set_user("Administrator")
		self.assertAlmostEqual(invoice_totals()["gross_profit"]["amount"], before + 60)

	def test_split_sale_history_and_cancellation(self):
		self.assertFalse(get_profile(self.profile.name).allow_rate_change)
		doc = self.bill()
		self.assertIn(doc.name, [row.name for row in past_sales(doc.name, "Draft")])
		doc.submit()
		self.assertEqual(doc.outstanding_amount, 0)
		self.assertEqual({p.mode_of_payment: p.amount for p in doc.payments}, {"Cash": 40, "bKash": 60})
		self.assertIn(doc.name, [row.name for row in past_sales(doc.name, "Paid")])
		with self.assertRaises(frappe.PermissionError):
			cancel_bill(doc.name, "Wrong quantity")
		frappe.set_user("Administrator")
		with self.assertRaises(frappe.ValidationError):
			cancel_bill(doc.name, " ")
		self.assertIn(doc.name, [row.name for row in invoice_totals()["recent"]])
		cancel_bill(doc.name, "Wrong quantity")
		audit = run_report("Shop Transaction Audit", filters=dict(from_date=today(), to_date=today(), search=doc.name))
		self.assertTrue(any("Wrong quantity" in row["detail"] for row in audit["result"]))
		self.assertNotIn(doc.name, [row.name for row in invoice_totals()["recent"]])
		self.assertEqual(doc.reload().docstatus, 2)
		self.assertTrue(frappe.db.exists("Comment", {"reference_name": doc.name, "content": ["like", "%Wrong quantity%"]}))
		self.assertEqual(frappe.db.get_value("Bin", {"item_code": self.item, "warehouse": self.profile.warehouse}, "actual_qty"), 4)

	def test_walk_in_credit_and_price_controls(self):
		with self.assertRaisesRegex(frappe.ValidationError, "registered customer"):
			self.bill(cash=20, mobile=0).submit()
		doc = self.bill(rate=110, cash=110, mobile=0)
		with self.assertRaises(frappe.PermissionError):
			doc.submit()
		frappe.set_user("Administrator")
		doc.reload().submit()
		self.assertTrue(frappe.db.exists("Comment", {"reference_name": doc.name, "content": ["like", "%Price override%"]}))

	def test_registered_customer_credit_at_selected_tier(self):
		customer = register_customer(f"Credit {frappe.generate_hash(length=10)}", "retail")
		doc = self.bill(customer=customer, cash=25, mobile=0)
		doc.selling_price_list = WHOLESALE
		row = doc.items[0]
		row.price_list_rate = 80
		row.discount_percentage = 10
		row.rate = 72
		frappe.db.set_single_value("Shop Settings", "cashier_discount_limit", 10)
		doc.submit()
		self.assertEqual(doc.reload().selling_price_list, WHOLESALE)
		self.assertEqual(doc.outstanding_amount, 47)

	def test_fixed_bill_discount_combines_with_line_discount(self):
		frappe.db.set_single_value("Shop Settings", "cashier_discount_limit", 10)
		customer = register_customer(f"Discount {frappe.generate_hash(length=10)}", "retail")
		doc = self.bill(customer=customer, cash=25, mobile=0)
		doc.items[0].discount_percentage = 5
		doc.items[0].rate = 95
		doc.apply_discount_on = "Net Total"
		doc.discount_amount = 6
		with self.assertRaisesRegex(frappe.PermissionError, "price approver"):
			doc.submit()

	def test_cashier_can_close_the_counter(self):
		self.bill().submit()
		name = frappe.db.get_value("POS Opening Entry", {"pos_profile": self.profile.name, "status": "Open"})
		closing = make_closing_entry_from_opening(frappe.get_doc("POS Opening Entry", name))
		closing.shop_drawer_movement = -10
		cash = next(row for row in closing.payment_reconciliation if row.mode_of_payment == "Cash")
		cash.closing_amount = 78
		cash.expected_amount = 78
		closing.insert()
		self.assertEqual((cash.opening_amount, cash.expected_amount, cash.difference), (50, 80, -2))
		with self.assertRaisesRegex(frappe.ValidationError, "confirm the count"):
			closing.submit()
		closing.reload()
		closing.shop_drawer_confirmed = 1
		with self.assertRaisesRegex(frappe.ValidationError, "voucher references"):
			closing.submit()
		closing.reload()
		closing.shop_drawer_confirmed = 1
		closing.shop_drawer_reference = "Practice cash payout voucher"
		with self.assertRaisesRegex(frappe.ValidationError, "reason for the cash difference"):
			closing.submit()
		closing.reload()
		closing.shop_drawer_confirmed = 1
		closing.shop_drawer_reference = "Practice cash payout voucher"
		closing.shop_drawer_note = "Drawer short after recount"
		closing.submit()
		cash = next(row for row in closing.reload().payment_reconciliation if row.mode_of_payment == "Cash")
		self.assertEqual((closing.docstatus, cash.expected_amount, cash.closing_amount, cash.difference),
			(1, 80, 78, -2))

	def test_cash_refund_reconciles_at_close(self):
		bill = self.bill(cash=100, mobile=0).submit()
		prepare(bill.name, [dict(options(bill.name)[0], qty=1)], "Wrong part", "Cash", post=True)
		name = frappe.db.get_value("POS Opening Entry", {"pos_profile": self.profile.name, "status": "Open"})
		closing = make_closing_entry_from_opening(frappe.get_doc("POS Opening Entry", name))
		closing.insert()
		cash = next(row for row in closing.payment_reconciliation if row.mode_of_payment == "Cash")
		self.assertEqual(cash.expected_amount, 50)
		cash.closing_amount = 50
		closing.shop_drawer_confirmed = 1
		closing.submit()
		self.assertEqual(cash.difference, 0)

	def test_shop_print_formats(self):
		self.assertEqual(self.profile.print_format, "Shop Counter Receipt")
		bill = self.bill().submit()
		note = prepare(bill.name, [dict(options(bill.name)[0], qty=1)], "Wrong part", "Cash", post=True)
		for fmt, size in (("Shop Counter Receipt", "80mm"), ("Shop A4 Invoice", "A4")):
			sale = frappe.get_print("Sales Invoice", bill.name, fmt)
			self.assertIn(size, sale)
			self.assertIn("bKash", sale)
			self.assertIn(self.item, sale)
			self.assertIn(bill.name, sale)
			with patch.object(frappe.local, "lang", "bn"):
				refund = frappe.get_print("Sales Invoice", note, fmt)
			self.assertIn("ফেরতের রসিদ", refund)
			self.assertIn("Wrong part", refund)
			self.assertIn(bill.name, refund)

	def test_pos_resolves_label_to_pack_unit(self):
		from erpnext.selling.page.point_of_sale.point_of_sale import get_items

		frappe.set_user("Administrator")
		item = frappe.get_doc("Item", self.item)
		pack = frappe.get_doc(doctype="UOM", uom_name=f"Pack-{self.item}").insert().name
		code = f"00{self.item}"
		item.append("uoms", {"uom": pack, "conversion_factor": 2})
		item.append("barcodes", {"barcode": code, "uom": pack})
		item.save()
		label = frappe.get_print("Item", item.name, "Shop Barcode Labels")
		self.assertIn(code, label)
		self.assertIn(pack, label)
		frappe.set_user(self.cashier)
		self.addCleanup(frappe.cache.delete_value, f"erpnext:barcode_scan:{code}")
		row = get_items(0, 10, RETAIL, "Products", self.profile.name, code)["items"][0]
		self.assertEqual((row["item_code"], row["uom"], row["conversion_factor"]), (self.item, pack, 2))

	def test_partial_damaged_cash_return(self):
		doc = self.bill(cash=200, mobile=0)
		doc.items[0].qty = 2
		doc.save().submit()
		line = dict(options(doc.name)[0], qty=1, damaged=True)
		args = (doc.name, frappe.as_json([line]), "Broken", "Cash")
		self.assertEqual(prepare(*args), 100)
		note = frappe.get_doc("Sales Invoice", prepare(*args, post=True))
		self.assertEqual(note.shop_return_reason, "Broken")
		self.assertEqual(note.paid_amount, -100)
		self.assertEqual(note.items[0].warehouse, damaged_warehouse(doc.company))
		self.assertEqual(frappe.db.get_value("Stock Ledger Entry", {"voucher_no": note.name}, "actual_qty"), 1)
		self.assertEqual(frappe.db.get_value("GL Entry", {"voucher_no": note.name,
			"account": note.payments[0].account, "is_cancelled": 0}, "credit"), 100)
		report = "Shop Return Summary"
		filters = dict(from_date=today(), to_date=today(), search=note.name)
		with patch.dict(frappe.local.form_dict, report_name=report, filters=frappe.as_json(filters), file_format_type="Excel"):
			with self.assertRaises(frappe.PermissionError):
				export_query()
			with self.assertRaises(frappe.PermissionError):
				download_report_pdf(report, filters)
			frappe.set_user("Administrator")
			manager = frappe.get_doc(doctype="User", email=f"refund-{frappe.generate_hash(length=10)}@example.invalid",
				first_name="Report Manager", send_welcome_email=0, roles=[{"role": "Shop Manager"}]).insert()
			frappe.set_user(manager.name)
			data = run_report(report, filters=filters)["result"]
			self.assertEqual([(r["name"], r["cash"], r["credit"]) for r in data if isinstance(r, dict)],
				[(note.name, 100, 0)])
			yesterday = add_days(today(), -1)
			older = run_report(report, filters=dict(from_date=yesterday, to_date=yesterday, search=note.name))
			self.assertFalse(older["result"])
			with patch.dict(frappe.local.form_dict, report_name=report, filters=frappe.as_json(filters), file_format_type="Excel"):
				export_query()
			workbook = load_workbook(BytesIO(frappe.response.filecontent), read_only=True)
			values = list(workbook.active.values)
			self.assertTrue(any(note.name in row and 100 in row for row in values))
			self.assertIn(100, values[-1])
			download_report_pdf(report, filters, no_letterhead=1)
			pdf = PdfReader(BytesIO(frappe.response.filecontent))
			printed = "".join(page.extract_text() for page in pdf.pages)
			self.assertGreaterEqual(printed.replace(" ", "").count("100.00"), 2)
			self.assertIn("Total", printed)
			frappe.set_user(self.cashier)
		with self.assertRaises(frappe.ValidationError):
			prepare(*args, post=True)
		self.assertEqual(options(doc.name)[0]["available"], 1)

	def test_split_return_requires_manager(self):
		customer = register_customer(f"Split {frappe.generate_hash(length=10)}", "retail")
		doc = self.bill(customer=customer, cash=200, mobile=0)
		doc.items[0].qty = 2
		doc.save().submit()
		with patch("bikeparts.returns.approval_limits", return_value=(100, 7)):
			line = dict(options(doc.name)[0], qty=1)
			prepare(doc.name, [line], "Wrong part", "Cash", post=True)
			line = dict(options(doc.name)[0], qty=1)
			args = (doc.name, [line], "Wrong part", "Customer Credit")
			with self.assertRaisesRegex(frappe.PermissionError, "shop manager"):
				prepare(*args, post=True)
			frappe.set_user("Administrator")
			note = prepare(*args, post=True)
			self.assertTrue(frappe.db.exists("Comment", {"reference_name": note, "content": ["like", "%approved%"]}))

	def test_return_age_and_amount_boundaries(self):
		from erpnext.controllers.sales_and_purchase_return import make_return_doc

		doc = self.bill().submit()
		with self.assertRaisesRegex(frappe.ValidationError, "Return Goods"):
			make_return_doc("Sales Invoice", doc.name).insert().submit()
		args = (doc.name, [dict(options(doc.name)[0], qty=1)], "Wrong part", "Cash")
		with patch("bikeparts.returns.approval_limits", return_value=(100, 7)):
			with patch("bikeparts.returns.today", return_value=add_days(doc.posting_date, 8)):
				with self.assertRaises(frappe.PermissionError):
					prepare(*args, post=True)
			with patch("bikeparts.returns.today", return_value=add_days(doc.posting_date, 7)):
				self.assertTrue(prepare(*args, post=True))

	def test_manager_approval_and_credit_return(self):
		customer = register_customer(f"Return {frappe.generate_hash(length=10)}", "retail")
		doc = self.bill(customer=customer, cash=25, mobile=0).submit()
		line = dict(options(doc.name)[0], qty=1)
		with self.assertRaises(frappe.ValidationError):
			prepare(doc.name, [line], "Wrong part", "Cash", post=True)
		args = (doc.name, [line], "Wrong part", "Customer Credit")
		with patch("bikeparts.returns.approval_limits", return_value=(99, 7)):
			with self.assertRaises(frappe.PermissionError):
				prepare(*args, post=True)
			frappe.set_user("Administrator")
			manager = frappe.get_doc(doctype="User", email=f"manager-{frappe.generate_hash(length=8)}@example.invalid",
				first_name="Return Manager", send_welcome_email=0, roles=[{"role": "Shop Manager"}]).insert()
			frappe.set_user(manager.name)
			note = frappe.get_doc("Sales Invoice", prepare(*args, post=True))
		self.assertEqual(note.paid_amount, 0)
		audit = run_report("Shop Transaction Audit", filters=dict(from_date=today(), to_date=today(), search=note.name))
		self.assertTrue(any(row["detail"] == "Exceptional return approved." for row in audit["result"]))
		result = run_report("Shop Return Summary", filters=dict(from_date=today(), to_date=today(), search=note.name))
		self.assertEqual([(r["credit"], r["cash"]) for r in result["result"] if isinstance(r, dict)], [(100, 0)])
		self.assertEqual(doc.reload().outstanding_amount, -25)
