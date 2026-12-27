import frappe
from frappe.permissions import setup_custom_perms

from bikeparts.shop_roles import ACCESS, ACCOUNTANT, ensure_base_permission


def execute():
	setup_custom_perms("Payment Entry")
	name = ensure_base_permission("Payment Entry", ACCOUNTANT, ACCESS["Payment Entry"][ACCOUNTANT])
	frappe.db.set_value("Custom DocPerm", name, "submit", 1)
	frappe.clear_cache(doctype="Payment Entry")
