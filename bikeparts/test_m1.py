from unittest.mock import patch

import frappe
from frappe.sessions import get as get_session_boot
from frappe.client import get as get_document
from frappe.desk.desk_page import get as get_page
from frappe.desk.query_report import export_query, get_report_doc, run as run_report
from frappe.permissions import can_export
from frappe.utils.print_format import download_report_pdf
from frappe.tests import IntegrationTestCase
from frappe.translate import get_all_translations, get_messages_for_boot
from frappe.utils import cint, today

from bikeparts.navigation import HOME, SHELL, get_tiles
from bikeparts.dashboard import invoice_totals
from bikeparts.setup import PROFILE, WALK_IN, configure_shop
from bikeparts.shop_roles import ACCOUNTANT, CASHIER, MANAGER, STOCK


class TestM1(IntegrationTestCase):
	def as_role(self, role):
		frappe.set_user("Administrator")
		user = frappe.get_doc(
			doctype="User",
			email=f"m1-{frappe.generate_hash(length=10)}@example.invalid",
			first_name="M1 Test",
			user_type="System User",
			send_welcome_email=0,
			roles=[{"role": role}],
		).insert()
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(user.name)

	def test_dashboard_totals_and_access(self):
		self.as_role(MANAGER)
		manager_data = invoice_totals()
		self.assertIn("gross_profit", manager_data)
		self.assertIn("stock_value", manager_data)
		self.assertIn("receivables", manager_data)
		self.assertIn("payables", manager_data)
		self.assertNotIn("cash", manager_data)
		self.assertNotIn("bank", manager_data)
		self.as_role(ACCOUNTANT)
		for period in ("Today", "Month", "Year"):
			data = invoice_totals(period)
			self.assertIn("gross_profit", data)
			self.assertIn("stock_value", data)
			for key in ("cash", "bank"):
				self.assertEqual(data[key]["filters"]["to_date"], data["filters"]["posting_date"][1][1])
			for key in ("receivables", "payables"):
				self.assertEqual(data[key]["filters"]["report_date"], data["filters"]["posting_date"][1][1])
			self.assertEqual(len(data["rows"]), 2)
			for row in data["rows"]:
				values = frappe.get_list(row["doctype"], filters=data["filters"], pluck="base_net_total", limit=0)
				self.assertAlmostEqual(row["amount"], sum(values))
		self.as_role(CASHIER)
		with self.assertRaises(frappe.PermissionError):
			invoice_totals()

	def test_setup_is_persisted_and_safe_to_repeat(self):
		shop = frappe.get_single("Shop Settings")
		self.assertTrue(frappe.db.get_single_value("Shop Settings", "company"))
		self.assertEqual(shop.pos_profile, PROFILE)
		profile = frappe.get_doc("POS Profile", shop.pos_profile)
		self.assertEqual((profile.currency, profile.customer), ("BDT", WALK_IN))
		self.assertEqual(profile.company, shop.company)
		self.assertTrue(profile.update_stock and profile.validate_stock_on_save)
		self.assertTrue(profile.allow_partial_payment and profile.allow_discount_change)
		self.assertFalse(profile.allow_rate_change)
		self.assertFalse(profile.taxes_and_charges)

		modes = {row.mode_of_payment: row.default for row in profile.payments}
		self.assertEqual(set(modes), {"Cash", "Bank Transfer", "bKash", "Nagad"})
		self.assertEqual(sum(modes.values()), 1)
		accounts = {
			frappe.db.get_value("Mode of Payment Account", {"parent": mode, "company": shop.company}, "default_account")
			for mode in modes
		}
		self.assertEqual(len(accounts), 4)
		self.assertNotIn(None, accounts)
		before = profile.modified
		configure_shop()
		self.assertEqual(frappe.db.get_value("POS Profile", PROFILE, "modified"), before)

	def test_locale_and_bangla(self):
		system = frappe.get_single("System Settings")
		self.assertEqual((system.date_format, system.time_zone, system.session_expiry), ("dd-mm-yyyy", "Asia/Dhaka", "08:00"))
		self.assertTrue(cint(system.enable_password_policy))
		self.assertEqual(get_all_translations("bn")["Sell:Bike Shop"], "বিক্রি")

	def test_counter_opening_wording_is_available_to_desk(self):
		self.as_role(CASHIER)
		for language, title, amount in (
			("en", "Open the Counter", "Starting Amount"),
			("bn", "বিক্রির কাউন্টার খুলুন", "শুরুর টাকার পরিমাণ"),
		):
			with self.subTest(language=language), patch.object(frappe.local, "lang", language):
				messages = get_messages_for_boot()
				self.assertEqual(messages["Create POS Opening Entry"], title)
				self.assertEqual(messages["Opening Amount"], amount)

	def test_cashier_tiles_and_direct_permissions(self):
		self.as_role(CASHIER)
		self.assertEqual([tile["id"] for tile in get_tiles()], ["sell", "return", "customers"])
		self.assertEqual(get_page("point-of-sale").name, "point-of-sale")
		self.assertEqual(get_page(HOME).name, HOME)
		self.assertTrue(frappe.has_permission("Customer", "create"))
		self.assertTrue(frappe.has_permission("Sales Invoice", "print"))
		self.assertTrue(frappe.has_permission("Sales Invoice", "submit"))
		for doctype, action in (
			("Sales Invoice", "cancel"), ("Sales Invoice", "export"),
			("Sales Invoice", "delete"), ("Stock Entry", "write"), ("Purchase Order", "create"), ("Account", "read"),
		):
			self.assertFalse(frappe.has_permission(doctype, action))
		from bikeparts.inventory import get_stock_alerts
		with self.assertRaises(frappe.PermissionError):
			get_stock_alerts()
		with self.assertRaises(frappe.PermissionError):
			get_document("Shop Settings")
		with self.assertRaises(frappe.PermissionError):
			get_report_doc("General Ledger")

	def test_inventory_role_can_prepare_receipt_and_cannot_post_stock(self):
		self.as_role(STOCK)
		products, stock, buy, reports = get_tiles()
		self.assertCountEqual(reports["reports"], ["Stock Balance", "Stock Ledger", "Shop Stock Alerts"])
		self.assertEqual(buy["id"], "buy")
		self.assertEqual(stock["id"], "stock")
		self.assertEqual(products["id"], "products")
		self.assertTrue(frappe.has_permission("Purchase Receipt", "create"))
		self.assertFalse(frappe.has_permission("Stock Reconciliation", "submit"))
		with self.assertRaises(frappe.PermissionError):
			get_page("point-of-sale")

	def test_standard_reports_run_for_shop_roles(self):
		company = frappe.db.get_single_value("Shop Settings", "company")
		date = today()
		for role in (STOCK, MANAGER, ACCOUNTANT):
			self.as_role(role)
			reports = get_tiles()[-1]["reports"]
			self.assertEqual("Balance Sheet" in reports, role == ACCOUNTANT)
			for name in reports:
				with self.subTest(role=role, report=name):
					filters = dict(company=company, from_date=date, to_date=date)
					if name in ("Profit and Loss Statement", "Balance Sheet"):
						filters.update(filter_based_on="Date Range", period_start_date=date, period_end_date=date,
							periodicity="Monthly", selected_view="Report")
					elif name == "Gross Profit":
						filters.update(group_by="Item Code", include_returned_invoices=1)
					elif name == "POS Register":
						filters.update(group_by="Cashier")
					elif name in ("Item-wise Sales Register", "Item-wise Purchase Register"):
						filters.update(group_by="Item")
					result = run_report(name, filters=filters, ignore_prepared_report=True)
					self.assertIsInstance(result["result"], list)
					ref = get_report_doc(name).ref_doctype
					with patch.dict(frappe.local.form_dict, report_name=name, filters=frappe.as_json(filters),
						file_format_type="Excel"):
						if not can_export(ref):
							with self.assertRaises(frappe.PermissionError):
								export_query()
						elif result["columns"]:
							export_query()
							self.assertTrue(frappe.response.filecontent.startswith(b"PK"))
					if not frappe.has_permission(ref, "print"):
						with self.assertRaises(frappe.PermissionError):
							download_report_pdf(name, filters)
					elif result["columns"]:
						download_report_pdf(name, filters, no_letterhead=1, ignore_prepared_report=True)
						self.assertTrue(frappe.response.filecontent.startswith(b"%PDF"))

	def test_manager_has_sales_report_but_cannot_cancel_invoice(self):
		self.as_role(MANAGER)
		self.assertEqual([tile["id"] for tile in get_tiles()], [
			"sell", "return", "products", "stock", "buy", "customers", "suppliers", "expenses", "dashboard", "reports",
		])
		self.assertEqual(get_report_doc("Sales Register").name, "Sales Register")
		self.assertFalse(frappe.has_permission("Sales Invoice", "cancel"))

	def test_manager_can_manage_products_and_prepare_stock_drafts(self):
		self.as_role(MANAGER)
		from bikeparts.catalog import add_product
		from bikeparts.inventory import save_stock_draft
		sku = add_product(f"M1-{frappe.generate_hash(length=8)}", "Test Pad", "Products", "Nos", retail_price=100)
		draft = save_stock_draft("count", sku, 2, "Shelf count")
		with self.assertRaises(frappe.PermissionError):
			frappe.get_doc(draft["doctype"], draft["name"]).submit()
		for doctype in ("Item", "Item Price", "Stock Entry", "Stock Reconciliation"):
			self.assertTrue(frappe.has_permission(doctype, "create"), doctype)
			self.assertTrue(frappe.has_permission(doctype, "write"), doctype)
		for doctype in ("Stock Entry", "Stock Reconciliation"):
			self.assertFalse(frappe.has_permission(doctype, "submit"), doctype)
			self.assertFalse(frappe.has_permission(doctype, "cancel"), doctype)

	def test_accountant_can_access_gl_and_payment_drafts(self):
		self.as_role(ACCOUNTANT)
		self.assertEqual([tile["id"] for tile in get_tiles()], ["customers", "suppliers", "money", "expenses", "dashboard", "reports"])
		reports = get_tiles()[-1]["reports"]
		self.assertEqual(len(reports), 17)
		for name in reports:
			self.assertEqual(get_report_doc(name).name, name)
		self.assertEqual(get_report_doc("General Ledger").name, "General Ledger")
		self.assertTrue(frappe.has_permission("Payment Entry", "create"))
		self.assertTrue(frappe.has_permission("Payment Entry", "submit"))
		with self.assertRaises(frappe.PermissionError):
			get_page("point-of-sale")

	def test_checkout_settings_and_denied_direct_request(self):
		from bikeparts.bikeparts.doctype.shop_settings.shop_settings import get_checkout_options, save_checkout

		original = get_checkout_options()["default_method"]
		new_method = "bKash" if original != "bKash" else "Cash"
		try:
			save_checkout("payment", new_method)
			self.assertEqual(get_checkout_options()["default_method"], new_method)
		finally:
			save_checkout("payment", original)
		with self.assertRaises(frappe.ValidationError):
			save_checkout("payment", "Missing method")
		self.as_role(MANAGER)
		with self.assertRaises(frappe.PermissionError):
			save_checkout("tax")

	def test_administrator_gets_settings_tile(self):
		self.assertIn("settings", [tile["id"] for tile in get_tiles()])

	def test_operational_desk_uses_only_shop_shell(self):
		self.as_role(CASHIER)
		with patch.object(frappe.local, "request", None, create=True):
			boot = get_session_boot()
		self.assertEqual(boot.home_page, HOME)
		self.assertEqual(list(boot.module_sidebars), [SHELL])
		self.assertEqual(boot.canonical_shell["DocType"]["Sales Invoice"], SHELL)
		self.assertEqual(
			{app["app_name"] for app in boot.app_data if app["on_apps_screen"]},
			{"bikeparts"},
		)
		self.assertFalse(boot.desk_settings["search_bar"])
