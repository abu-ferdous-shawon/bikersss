from unittest.mock import patch

import frappe
from erpnext.stock.utils import scan_barcode
from frappe.tests import IntegrationTestCase
from frappe.utils import add_days, today

from bikeparts.catalog import add_barcode, add_product
from bikeparts.pricing import get_product_prices, save_product_prices
from bikeparts.setup import RETAIL
from bikeparts.shop_roles import CASHIER, STOCK


class TestCatalog(IntegrationTestCase):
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
		name = add_product(f" {sku} ", " Test Brake Pad ", "Products", "Nos", brand,
			image="/files/pad.jpg", compatibility=[{"motorcycle_make": "Test", "motorcycle_model": "125"}])

		item = frappe.get_doc("Item", name)
		self.assertEqual(item.image, "/files/pad.jpg")
		self.assertEqual(item.custom_motorcycle_compatibility[0].motorcycle_model, "125")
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

	def test_inventory_manager_adds_barcode_to_existing_product(self):
		token = frappe.generate_hash(length=8)
		sku = add_product(f"TEST-BARCODE-{token}", "Test Brake Pad", "Products", "Nos")
		barcode = f"00{token}"
		self.sign_in_as(STOCK)
		add_barcode(sku, f" {barcode} ")
		add_barcode(sku, f"SECOND-{token}")

		item = frappe.get_doc("Item", sku)
		self.assertEqual([row.barcode for row in item.barcodes], [barcode, f"SECOND-{token}"])
		self.assertFalse(frappe.db.exists("Stock Ledger Entry", {"item_code": sku}))
		self.addCleanup(frappe.cache.delete_value, f"erpnext:barcode_scan:{barcode}")
		self.assertEqual(scan_barcode(barcode)["item_code"], sku)
		self.assertTrue(frappe.has_permission("Item", "print", item))
		labels = frappe.get_print("Item", sku, "Shop Barcode Labels")
		self.assertEqual(labels.count('class="shop-label"'), 2)
		self.assertIn("data:image/svg+xml;base64,", labels)
		self.assertIn(f"<div>{barcode}</div>", labels)

	def test_duplicate_barcode_cannot_be_added_to_same_or_different_product(self):
		token = frappe.generate_hash(length=8)
		first = add_product(f"TEST-BARCODE-A-{token}", "Test Brake Pad", "Products", "Nos")
		second = add_product(f"TEST-BARCODE-B-{token}", "Test Oil Seal", "Products", "Nos")
		barcode = f"TEST-BARCODE-{token}"
		add_barcode(first, barcode)

		for item in (first, second):
			with self.subTest(item=item), self.assertRaisesRegex(frappe.ValidationError, "already registered"):
				add_barcode(item, barcode)
		self.assertEqual(frappe.db.count("Item Barcode", {"barcode": barcode}), 1)
		self.assertFalse(frappe.get_doc("Item", second).barcodes)

	def test_blank_barcode_is_rejected(self):
		sku = add_product(f"TEST-BARCODE-{frappe.generate_hash(length=8)}", "Test Brake Pad", "Products", "Nos")
		with self.assertRaisesRegex(frappe.ValidationError, "Scan or enter a barcode"):
			add_barcode(sku, " ")
		self.assertFalse(frappe.get_doc("Item", sku).barcodes)

	def test_cashier_cannot_add_barcode_directly(self):
		token = frappe.generate_hash(length=8)
		sku = add_product(f"TEST-BARCODE-{token}", "Test Brake Pad", "Products", "Nos")
		self.sign_in_as(CASHIER)

		with self.assertRaises(frappe.PermissionError):
			add_barcode(sku, f"TEST-BARCODE-{token}")
		self.assertFalse(frappe.get_doc("Item", sku).barcodes)

	def test_inventory_manager_can_save_and_update_stock_unit_prices(self):
		sku = add_product(f"TEST-PRICE-{frappe.generate_hash(length=8)}", "Test Brake Pad", "Products", "Nos")
		future_price = frappe.get_doc(
			doctype="Item Price",
			item_code=sku,
			price_list=RETAIL,
			uom="Nos",
			valid_from=add_days(today(), 7),
			price_list_rate=110,
		).insert()
		self.sign_in_as(STOCK)

		save_product_prices(sku, buying=50, retail=85, wholesale=70)
		self.assertEqual(get_product_prices(sku), {"buying": 50, "retail": 85, "wholesale": 70})
		save_product_prices(sku, buying=0, retail=90)
		self.assertEqual(get_product_prices(sku), {"buying": 0, "retail": 90, "wholesale": 70})
		self.assertEqual(frappe.db.count("Item Price", {"item_code": sku}), 4)
		self.assertEqual(frappe.db.get_value("Item Price", future_price.name, "price_list_rate"), 110)
		self.assertFalse(frappe.db.exists("Stock Ledger Entry", {"item_code": sku}))

	def test_failed_price_save_rolls_back_earlier_changes(self):
		sku = add_product(f"TEST-PRICE-{frappe.generate_hash(length=8)}", "Test Brake Pad", "Products", "Nos")
		with (
			patch.dict("bikeparts.pricing.PRICE_LISTS", {"wholesale": "Missing Test Price List"}),
			self.assertRaisesRegex(frappe.ValidationError, "Enable the Missing Test Price List"),
		):
			save_product_prices(sku, buying=50, wholesale=70)
		self.assertFalse(frappe.db.exists("Item Price", {"item_code": sku}))

	def test_negative_price_is_rejected(self):
		sku = add_product(f"TEST-PRICE-{frappe.generate_hash(length=8)}", "Test Brake Pad", "Products", "Nos")
		with self.assertRaisesRegex(frappe.ValidationError, "Enter a price of zero or higher"):
			save_product_prices(sku, retail=-1)
		self.assertFalse(frappe.db.exists("Item Price", {"item_code": sku}))

	def test_cashier_cannot_use_product_price_editor_directly(self):
		sku = add_product(f"TEST-PRICE-{frappe.generate_hash(length=8)}", "Test Brake Pad", "Products", "Nos")
		self.sign_in_as(CASHIER)
		with self.assertRaises(frappe.PermissionError):
			get_product_prices(sku)
		with self.assertRaises(frappe.PermissionError):
			save_product_prices(sku, retail=80)
		self.assertFalse(frappe.db.exists("Item Price", {"item_code": sku}))
	def test_add_product_is_all_or_nothing(self):
		token = frappe.generate_hash(length=8)
		self.sign_in_as(STOCK)
		add_product(f"ONE-{token}", "Test Pad", "Products", "Nos", barcode=f"B-{token}",
			cost_price=50, retail_price=80, wholesale_price=70, minimum_stock=3)
		self.assertEqual(get_product_prices(f"ONE-{token}"), {"buying": 50, "retail": 80, "wholesale": 70})
		with self.assertRaises(frappe.ValidationError):
			add_product(f"TWO-{token}", "Test Pad", "Products", "Nos", barcode=f"B-{token}")
		self.assertFalse(frappe.db.exists("Item", f"TWO-{token}"))
