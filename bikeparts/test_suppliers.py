import frappe
from frappe.tests import IntegrationTestCase

from bikeparts.shop_roles import MANAGER, STOCK
from bikeparts.suppliers import register_supplier


class TestSuppliers(IntegrationTestCase):
	def sign_in_as(self, role):
		user = frappe.get_doc(
			doctype="User", email=f"supplier-{frappe.generate_hash(length=10)}@example.invalid",
			first_name="Supplier Test", user_type="System User", send_welcome_email=0,
			roles=[{"role": role}],
		).insert()
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.set_user(user.name)

	def test_manager_registers_supplier_with_contact(self):
		self.sign_in_as(MANAGER)
		name = register_supplier(f"Test Supplier {frappe.generate_hash(length=8)}", "01700000000")
		self.assertTrue(frappe.db.get_value("Supplier", name, "supplier_primary_contact"))

	def test_inventory_role_cannot_register_supplier(self):
		self.sign_in_as(STOCK)
		with self.assertRaises(frappe.PermissionError):
			register_supplier("Restricted Supplier")

	def test_contact_person_is_saved(self):
		self.sign_in_as(MANAGER)
		name = register_supplier(
			f"Test Supplier {frappe.generate_hash(length=8)}", "01700000000", contact_name="Karim"
		)
		contact = frappe.db.get_value("Supplier", name, "supplier_primary_contact")
		self.assertEqual(frappe.db.get_value("Contact", contact, "first_name"), "Karim")
