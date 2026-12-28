import frappe
from frappe.tests import IntegrationTestCase

from bikeparts.catalog import add_product
from bikeparts.dashboard import invoice_totals
from bikeparts.inventory import APPROVER, get_stock_alerts, get_stock_context, save_stock_draft, set_stock_minimum
from bikeparts.shop_roles import STOCK


class TestInventory(IntegrationTestCase):
	def test_compatibility_and_stock_alerts(self):
		sku = add_product(f"TEST-FIT-{frappe.generate_hash(length=8)}", "Test Lever", "Products", "Nos")
		item = frappe.get_doc("Item", sku)
		item.append("custom_motorcycle_compatibility", {"motorcycle_make": "Yamaha", "motorcycle_model": "FZ"})
		item.append("custom_motorcycle_compatibility", {"motorcycle_make": "Yamaha", "motorcycle_model": "FZS"})
		item.save()
		self.assertEqual(len(item.reload().custom_motorcycle_compatibility), 2)
		item.append("custom_motorcycle_compatibility", {"motorcycle_make": " yamaha ", "motorcycle_model": "fz"})
		with self.assertRaisesRegex(frappe.ValidationError, "already listed"):
			item.save()
		alert = next(row for row in get_stock_alerts() if row["sku"] == sku)
		self.assertEqual(alert["quantity"], 0)
		set_stock_minimum(sku, 3)
		alert = next(row for row in get_stock_alerts() if row["sku"] == sku)
		self.assertEqual(alert["minimum"], 3)
		self.assertIn(sku, [row["sku"] for row in invoice_totals()["stock_alerts"]["out"]])
		shop = get_stock_context()
		frappe.get_doc(doctype="Stock Entry", stock_entry_type="Material Receipt", company=shop["company"],
			items=[dict(item_code=sku, t_warehouse=shop["warehouse"], qty=3, basic_rate=20)]).insert().submit()
		alerts = invoice_totals()["stock_alerts"]
		self.assertIn(sku, [row["sku"] for row in alerts["low"]])
		self.assertNotIn(sku, [row["sku"] for row in alerts["out"]])

	def test_count_damage_and_loss_post_through_erpnext(self):
		shop = get_stock_context()
		sku = add_product(f"TEST-STOCK-{frappe.generate_hash(length=8)}", "Test Lever", "Products", "Nos")
		source = shop["warehouse"]
		frappe.get_doc(
			doctype="Stock Entry", stock_entry_type="Material Receipt", company=shop["company"],
			items=[{"item_code": sku, "t_warehouse": source, "qty": 10, "basic_rate": 20}],
		).insert().submit()
		user = frappe.get_doc(
			doctype="User", email=f"stock-{frappe.generate_hash(length=10)}@example.invalid",
			first_name="Inventory Test", user_type="System User", send_welcome_email=0,
			roles=[{"role": STOCK}, {"role": APPROVER}],
		).insert()
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(user.name)
		count = frappe.get_doc(
			doctype="Stock Reconciliation", company=shop["company"], purpose="Stock Reconciliation",
			items=[{"item_code": sku, "warehouse": source, "qty": 9, "valuation_rate": 20}],
		).insert()
		with self.assertRaisesRegex(frappe.ValidationError, "Enter a count or adjustment reason"):
			count.submit()
		draft = save_stock_draft("count", sku, 9, "Physical count")
		frappe.get_doc(draft["doctype"], draft["name"]).submit()
		for action in ("damage", "loss"):
			draft = save_stock_draft(action, sku, 1, "Inventory test")
			frappe.get_doc(draft["doctype"], draft["name"]).submit()
		self.assertEqual(frappe.db.get_value("Bin", {"item_code": sku, "warehouse": source}, "actual_qty"), 7)
		self.assertEqual(frappe.db.get_value("Bin", {"item_code": sku, "warehouse": shop["damaged"]}, "actual_qty"), 1)
