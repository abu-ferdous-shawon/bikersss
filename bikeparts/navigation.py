import frappe

from bikeparts.shop_roles import ACCOUNTANT, MANAGER, SELLING_ROLES, SHOP_ROLES, STOCK

HOME = "bike-shop"
SHELL = "Bike Shop"


def can_open_shop():
	return bool(set(frappe.get_roles()).intersection((*SHOP_ROLES, "System Manager")))


def get_tiles():
	roles = set(frappe.get_roles())
	admin = "System Manager" in roles
	purchase = "Purchase Order" if admin or MANAGER in roles else "Purchase Receipt"
	report = "General Ledger" if admin or ACCOUNTANT in roles else "Sales Register"
	return [
		{"id": key, "route": route}
		for key, allowed, route in (
			("sell", SELLING_ROLES, ["point-of-sale"]),
			("return", SELLING_ROLES, ["List", "Sales Invoice"]),
			("buy", (MANAGER, STOCK), ["List", purchase]),
			("products", (MANAGER, STOCK), ["List", "Item"]),
			("stock", (MANAGER, STOCK), ["bike-shop", "stock"]),
			("customers", SELLING_ROLES, ["List", "Customer"]),
			("suppliers", (MANAGER,), ["List", "Supplier"]),
			("money", (ACCOUNTANT,), ["List", "Payment Entry"]),
			("reports", (MANAGER, ACCOUNTANT), ["query-report", report]),
			("settings", (), ["Form", "Shop Settings"]),
		)
		if (admin or roles.intersection(allowed)) and can_open_route(route)
	]


def can_open_route(route):
	if route[0] == "Form":
		return frappe.has_permission(route[1], "read")
	if route[0] == "List":
		return frappe.has_permission(route[1], "read")
	if route[0] == "query-report":
		report = frappe.get_cached_doc("Report", route[1])
		return not report.disabled and report.is_permitted() and frappe.has_permission(report.ref_doctype, "report")
	return frappe.get_cached_doc("Page", route[0]).is_permitted()


def configure_desk(bootinfo):
	if not bootinfo.sysdefaults.get("setup_complete") or not can_open_shop():
		return

	bootinfo.bikeparts_tiles = get_tiles()
	bootinfo.home_page = HOME
	if "System Manager" in frappe.get_roles():
		bootinfo.bikeparts_settings = frappe.has_permission("Shop Settings")
		return
	bootinfo.desk_settings["search_bar"] = 0
	bootinfo.bikeparts_hide_search = True
	if SHELL not in bootinfo.module_sidebars:
		return

	# Keep operational users in the shop's shell. Standard document and report
	# access still uses Frappe role and record permissions.
	bootinfo.home_shell = SHELL
	bootinfo.module_sidebars = {SHELL: bootinfo.module_sidebars[SHELL]}
	bootinfo.entity_module = {name: SHELL for name in bootinfo.entity_module}
	bootinfo.canonical_shell = {
		kind: dict.fromkeys(entities, SHELL) for kind, entities in bootinfo.canonical_shell.items()
	}
	bootinfo.studio_apps = []
	bootinfo.desktop_icons = []
	for app in bootinfo.app_data:
		if app["app_name"] != "bikeparts":
			app.update(on_apps_screen=False, dock=[])
