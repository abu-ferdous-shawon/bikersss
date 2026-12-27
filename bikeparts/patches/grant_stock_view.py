import frappe
from frappe.permissions import setup_custom_perms

from bikeparts.shop_roles import MANAGER, STOCK, VIEW, ensure_base_permission


def execute():
	setup_custom_perms("Bin")
	for role in (MANAGER, STOCK):
		name = ensure_base_permission("Bin", role, VIEW)
		frappe.db.set_value("Custom DocPerm", name, "read", 1)
	frappe.clear_cache(doctype="Bin")