import frappe
from frappe.desk.search import search_widget
from frappe.tests import IntegrationTestCase

from bikeparts.customers import get_customer_activity, register_customer
from bikeparts.setup import RETAIL, WHOLESALE
from bikeparts.shop_roles import CASHIER, STOCK


class TestCustomers(IntegrationTestCase):
	def sign_in_as(self, role):
		user = frappe.get_doc(
			doctype="User", email=f"customer-test-{frappe.generate_hash(length=10)}@example.invalid",
			first_name="Customer Test", user_type="System User", send_welcome_email=0,
			roles=[{"role": role}],
		).insert()
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(user.name)

	def test_cashier_registers_customer_with_primary_contact(self):
		name = f"Retail Test {frappe.generate_hash(length=8)}"
		self.sign_in_as(CASHIER)
		customer = frappe.get_doc("Customer", register_customer(name, "retail", "01700000000", "retail@example.com"))
		self.assertEqual(customer.customer_group, RETAIL)
		self.assertTrue(customer.customer_primary_contact)
		self.assertEqual(customer.mobile_no, "01700000000")
		self.assertTrue(frappe.get_meta("Customer").get_field("mobile_no").in_standard_filter)
		self.assertIn(customer.name, [row[0] for row in search_widget("Customer", customer.mobile_no)])
		self.assertEqual(customer.email_id, "retail@example.com")
		self.assertEqual(get_customer_activity(customer.name)["invoice_dues"], 0)
		with self.assertRaises(frappe.PermissionError):
			register_customer(f"{name} Credit", "retail", credit_limit=5000)

	def test_administrator_can_set_wholesale_and_credit_limit(self):
		name = f"Wholesale Test {frappe.generate_hash(length=8)}"
		customer = frappe.get_doc("Customer", register_customer(name, "wholesale", credit_limit=5000))
		self.assertEqual(customer.customer_group, WHOLESALE)
		self.assertEqual(customer.default_price_list, WHOLESALE)
		self.assertEqual(customer.credit_limits[0].credit_limit, 5000)
		self.assertEqual(customer.credit_limits[0].company, frappe.db.get_single_value("Shop Settings", "company"))

	def test_inventory_role_cannot_register_customer(self):
		self.sign_in_as(STOCK)
		with self.assertRaises(frappe.PermissionError):
			register_customer("Restricted Test Customer", "retail")
