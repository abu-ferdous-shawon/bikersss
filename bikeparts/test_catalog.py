import frappe
from frappe.tests import IntegrationTestCase

from bikeparts.catalog import add_product
from bikeparts.shop_roles import CASHIER, STOCK


class TestProductRegistration(IntegrationTestCase):
	def sign_in_as(self, role):
		user = frappe.get_doc(
			doctype="User",
			email=f"catalog-{frappe.generate_hash(length=10)}@example.invalid",
			first_name="Catalog Test",
			user_type="System User",
			send_welcome_email=0,
			roles=[{"role": role}],
		).insert()
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(user.name)

	def test_inventory_manager_creates_standard_item_without_posting_stock_or_prices(self):
		sku = f"TEST-CATALOG-{frappe.generate_hash(length=8)}"
		brand = frappe.get_doc(doctype="Brand", brand=f"Test Brand {sku}").insert().name
		self.sign_in_as(STOCK)
		name = add_product(f" {sku} ", " Test Brake Pad ", "Products", "Nos", brand)

		item = frappe.get_doc("Item", name)
		self.assertEqual((item.name, item.item_code, item.item_name), (sku, sku, "Test Brake Pad"))
		self.assertEqual((item.item_group, item.stock_uom, item.brand), ("Products", "Nos", brand))
		self.assertTrue(item.is_stock_item and item.is_purchase_item and item.is_sales_item)
		self.assertFalse(frappe.db.exists("Stock Ledger Entry", {"item_code": sku}))
		self.assertFalse(frappe.db.exists("Item Price", {"item_code": sku}))

		with self.assertRaisesRegex(frappe.ValidationError, "SKU is already in use"):
			add_product(sku, "Another product", "Products", "Nos")
		self.assertEqual(frappe.db.get_value("Item", sku, "item_name"), "Test Brake Pad")

	def test_invalid_product_leaves_no_item(self):
		sku = f"TEST-CATALOG-{frappe.generate_hash(length=8)}"
		group = frappe.db.get_value("Item Group", {"is_group": 1})
		for product, category, message in (
			(" ", "Products", "Enter both a SKU and a product name"),
			("Test Brake Pad", group, "Choose a category"),
		):
			with self.subTest(product=product, category=category):
				with self.assertRaisesRegex(frappe.ValidationError, message):
					add_product(sku, product, category, "Nos")
				self.assertFalse(frappe.db.exists("Item", sku))

	def test_cashier_cannot_create_a_product_directly(self):
		self.sign_in_as(CASHIER)
		sku = f"TEST-CATALOG-{frappe.generate_hash(length=8)}"
		with self.assertRaises(frappe.PermissionError):
			add_product(sku, "Test Brake Pad", "Products", "Nos")
		self.assertFalse(frappe.db.exists("Item", sku))
