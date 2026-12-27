import frappe
from frappe.permissions import setup_custom_perms

from bikeparts.shop_roles import DRAFT, SELLING_ROLES, ensure_base_permission


def execute():
	setup_custom_perms("POS Closing Entry")
	for role in SELLING_ROLES:
		name = ensure_base_permission("POS Closing Entry", role, DRAFT)
		frappe.db.set_value("Custom DocPerm", name, "submit", 1)
	frappe.clear_cache(doctype="POS Closing Entry")