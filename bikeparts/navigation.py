import frappe
from bikeparts.fields import SHOP_LIST_COLUMNS

from bikeparts.shop_roles import ACCOUNTANT, MANAGER, SELLING_ROLES, SHOP_ROLES, STOCK
from bikeparts.shop_roles import BUSINESS_REPORTS, FINANCE_REPORTS, STOCK_REPORTS

HOME = "bike-shop"
SHELL = "Bike Shop"


def can_open_shop():
	return bool(set(frappe.get_roles()).intersection((*SHOP_ROLES, "System Manager")))


def get_tiles():
	roles = set(frappe.get_roles())
	admin = "System Manager" in roles
	tiles = [
		{"id": key, "route": route}
		for key, allowed, route in (
			("sell", SELLING_ROLES, ["point-of-sale"]),
			("return", SELLING_ROLES, ["List", "Sales Invoice"]),
			("products", (MANAGER, STOCK), ["List", "Item"]),
			("stock", (MANAGER, STOCK), ["bike-shop-stock"]),
			("buy", (MANAGER, STOCK), ["List", "Purchase Order"]),
			("customers", (*SELLING_ROLES, ACCOUNTANT), ["List", "Customer"]),
			("suppliers", (MANAGER, ACCOUNTANT), ["List", "Supplier"]),
			("money", (ACCOUNTANT,), ["bike-shop", "money"]),
			("expenses", (MANAGER, ACCOUNTANT), ["List", "Shop Expense"]),
			("dashboard", (MANAGER, ACCOUNTANT), ["bike-shop", "dashboard"]),
			("settings", (), ["Form", "Shop Settings"]),
		)
		if (admin or roles.intersection(allowed)) and can_open_route(route)
	]
	for tile in tiles:
		if tile["id"] == "money":
			company = frappe.db.get_single_value("Shop Settings", "company")
			tile["company"] = company
			tile["accounts"] = money_accounts(company) if company else []
	if admin or roles.intersection((MANAGER, STOCK, ACCOUNTANT)):
		reports = [name for name in (*BUSINESS_REPORTS, *STOCK_REPORTS, *FINANCE_REPORTS,
			"Shop Stock Alerts", "Shop Return Summary", "Shop Expense Totals", "Shop Transaction Audit")
			if can_open_route(["query-report", name])]
		if reports:
			tiles.append({"id": "reports", "route": ["bike-shop", "reports"], "reports": reports,
				"company": frappe.db.get_single_value("Shop Settings", "company")})
	return tiles


def money_accounts(company):
	return frappe.get_list("Account", filters={
		"company": company, "account_type": ["in", ["Cash", "Bank"]], "is_group": 0,
	}, fields=["name", "account_name", "account_type"], order_by="account_type desc, name", limit=0)


def can_open_route(route):
	if route == ["bike-shop", "money"]:
		return frappe.has_permission("Account", "read") and can_open_route(["query-report", "General Ledger"])
	if route in (["point-of-sale"], ["List", "Sales Invoice"]) and not frappe.has_permission("Sales Invoice", "submit"):
		return False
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
	bootinfo.bikeparts_record_types = [*SHOP_LIST_COLUMNS, "Shop Settings"]
	bootinfo.home_page = HOME
	if "System Manager" in frappe.get_roles():
		bootinfo.bikeparts_settings = frappe.has_permission("Shop Settings")
	for setting in ("search_bar", "show_my_space", "view_switcher", "form_sidebar", "bulk_actions", "form_navigation_buttons", "dashboard"):
		bootinfo.desk_settings[setting] = 0
	bootinfo.allowed_reports = {}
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
