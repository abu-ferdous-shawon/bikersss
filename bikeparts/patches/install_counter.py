import frappe
from frappe.permissions import setup_custom_perms

from bikeparts.counter import CANCEL, OVERRIDE
from bikeparts.setup import PROFILE, RETAIL, WHOLESALE
from bikeparts.shop_roles import DRAFT, SELLING_ROLES, ensure_base_permission


def execute():
	for role in (CANCEL, OVERRIDE):
		if not frappe.db.exists("Role", role):
			frappe.get_doc(doctype="Role", role_name=role, desk_access=1).insert()
	setup_custom_perms("Sales Invoice")
	for role in SELLING_ROLES:
		name = ensure_base_permission("Sales Invoice", role, DRAFT)
		frappe.db.set_value("Custom DocPerm", name, "submit", 1)
	for doctype in ("POS Settings", "Stock Settings"):
		setup_custom_perms(doctype)
		for role in SELLING_ROLES:
			name = ensure_base_permission(doctype, role, ("read",))
			frappe.db.set_value("Custom DocPerm", name, "read", 1)
		frappe.clear_cache(doctype=doctype)
	name = ensure_base_permission("Sales Invoice", CANCEL, ("read", "cancel"))
	frappe.db.set_value("Custom DocPerm", name, "cancel", 1)
	frappe.clear_cache(doctype="Sales Invoice")
	if frappe.db.exists("POS Profile", PROFILE):
		frappe.db.set_value("POS Profile", PROFILE, {"allow_partial_payment": 1, "allow_discount_change": 1})
	for tier in (RETAIL, WHOLESALE):
		for customer in frappe.get_all("Customer", {"customer_group": tier, "default_price_list": ["is", "not set"]}, pluck="name"):
			frappe.db.set_value("Customer", customer, "default_price_list", tier)
