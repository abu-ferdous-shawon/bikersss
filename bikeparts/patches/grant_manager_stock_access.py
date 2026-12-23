import frappe
from frappe.permissions import setup_custom_perms

from bikeparts.shop_roles import MANAGER, MANAGER_STOCK_ACCESS, ensure_base_permission


def execute():
	for doctype, actions in MANAGER_STOCK_ACCESS.items():
		setup_custom_perms(doctype)
		name = ensure_base_permission(doctype, MANAGER, actions)
		frappe.db.set_value("Custom DocPerm", name, dict.fromkeys(actions, 1))
		frappe.clear_cache(doctype=doctype)
