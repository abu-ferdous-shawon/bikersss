import frappe

from bikeparts.setup import PROFILE
from bikeparts.shop_roles import EDIT, STOCK, ensure_base_permission


def execute():
	if frappe.db.exists("POS Profile", PROFILE) and not frappe.db.get_value("POS Profile", PROFILE, "print_format"):
		frappe.db.set_value("POS Profile", PROFILE, "print_format", "Shop Counter Receipt")
	name = ensure_base_permission("Item", STOCK, EDIT)
	frappe.db.set_value("Custom DocPerm", name, "print", 1)
	frappe.clear_cache(doctype="Item")
