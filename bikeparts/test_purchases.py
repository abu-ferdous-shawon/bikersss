import frappe
from erpnext.accounts.doctype.purchase_invoice.purchase_invoice import make_debit_note
from erpnext.buying.doctype.purchase_order.purchase_order import make_purchase_receipt
from erpnext.stock.doctype.purchase_receipt.purchase_receipt import make_purchase_invoice, make_purchase_return
from frappe.tests import IntegrationTestCase
from erpnext.stock import get_warehouse_account

from bikeparts.catalog import add_product
from bikeparts.purchases import defaults, latest_receipt_cost, save_order, validate_posting
from bikeparts.shop_roles import MANAGER, STOCK
from bikeparts.suppliers import register_supplier


class TestPurchases(IntegrationTestCase):
	def test_order_through_return(self):
		key = frappe.generate_hash(length=8)
		item = add_product(f"M3-{key}", "Test spoke", "Products", "Nos")
		supplier = register_supplier(f"M3 supplier {key}")
		users = {}
		for role in (MANAGER, STOCK):
			users[role] = frappe.get_doc(
				doctype="User", email=f"{role.split()[0]}-{key}@example.invalid",
				first_name="Purchase test", send_welcome_email=0, roles=[{"role": role}],
			).insert().name
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(users[MANAGER])
		products = frappe.as_json([{"item_code": item, "qty": 4, "rate": 20}])
		name = save_order(supplier, defaults()["schedule_date"], products)
		order = frappe.get_doc("Purchase Order", name).submit()
		frappe.set_user(users[STOCK])
		with self.assertRaises(frappe.PermissionError):
			save_order(supplier, defaults()["schedule_date"], products)
		self.assertFalse(frappe.has_permission("Purchase Order", "submit"))
		self.assertFalse(frappe.has_permission("Purchase Invoice", "submit"))
		first = make_purchase_receipt(order.name)
		first.items[0].qty = 1
		first.insert().submit()
		warehouse = frappe.get_doc("Warehouse", first.items[0].warehouse)
		stock_value = frappe.db.get_value("Stock Ledger Entry", {"voucher_no": first.name,
			"warehouse": warehouse.name, "item_code": item, "is_cancelled": 0}, "stock_value_difference")
		inventory = frappe.get_all("GL Entry", filters={"voucher_no": first.name, "voucher_type": first.doctype,
			"account": get_warehouse_account(warehouse), "is_cancelled": 0}, fields=["debit", "credit"])
		self.assertEqual(stock_value, 20)
		self.assertEqual(sum(row.debit - row.credit for row in inventory), stock_value)
		self.assertEqual(order.reload().per_received, 25)
		second = make_purchase_receipt(order.name)
		second.insert().submit()
		self.assertEqual(order.reload().per_received, 100)
		self.assertEqual(latest_receipt_cost(item), 20)
		frappe.set_user(users[MANAGER])
		other = frappe.get_doc(doctype="Purchase Order", supplier=supplier, **defaults(),
			items=[{"item_code": item, "qty": 1, "rate": 22}]).insert().submit()
		extra = make_purchase_receipt(other.name).insert().submit()
		self.assertEqual(latest_receipt_cost(item), 22)
		extra.cancel()
		second.cancel()
		self.assertEqual(latest_receipt_cost(item), 20)
		bill = make_purchase_invoice(first.name)
		bill.insert()
		bill.update_stock = 1
		with self.assertRaisesRegex(frappe.ValidationError, "received goods"):
			validate_posting(bill)
		bill.update_stock = 0
		bill.submit()
		self.assertEqual(bill.outstanding_amount, 20)
		self.assertFalse(frappe.db.exists("Stock Ledger Entry", {"voucher_no": bill.name}))
		make_purchase_return(first.name).insert().submit()
		credit = make_debit_note(bill.name)
		credit.insert().submit()
		self.assertEqual(frappe.db.get_value("Bin", {"item_code": item, "warehouse": first.items[0].warehouse}, "actual_qty"), 0)
		self.assertEqual(latest_receipt_cost(item), 20)
