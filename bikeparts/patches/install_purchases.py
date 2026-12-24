import frappe
from frappe.custom.doctype.property_setter.property_setter import make_property_setter
from frappe.permissions import setup_custom_perms

from bikeparts.shop_roles import DRAFT, MANAGER, STOCK, ensure_base_permission


def execute():
	for doctype in ("Purchase Order", "Purchase Receipt", "Purchase Invoice"):
		setup_custom_perms(doctype)
		roles = (MANAGER, STOCK) if doctype == "Purchase Receipt" else (MANAGER,)
		for role in roles:
			name = ensure_base_permission(doctype, role, DRAFT)
			rights = {"submit": 1}
			if role == MANAGER:
				rights["cancel"] = 1
			frappe.db.set_value("Custom DocPerm", name, rights)
		meta = frappe.get_meta(doctype)
		for field in ("incoterm", "named_place", "shipping_rule", "terms", "tc_name", "letter_head", "select_print_heading"):
			if meta.has_field(field):
				make_property_setter(doctype, field, "hidden", 1, "Check")
		frappe.clear_cache(doctype=doctype)
