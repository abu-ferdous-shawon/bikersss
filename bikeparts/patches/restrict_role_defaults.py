import frappe

from bikeparts.shop_roles import ACCESS


def execute():
	# Correct Frappe's implicit Read and Export defaults on shop roles already seeded by M1.
	for doctype, rules in ACCESS.items():
		for role, actions in rules.items():
			values = {action: 0 for action in ("read", "export") if action not in actions}
			if not values:
				continue
			name = frappe.db.get_value(
				"Custom DocPerm", {"parent": doctype, "role": role, "permlevel": 0, "if_owner": 0}, "name"
			)
			if name:
				frappe.db.set_value("Custom DocPerm", name, values)
		frappe.clear_cache(doctype=doctype)
