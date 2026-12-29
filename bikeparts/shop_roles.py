import frappe
from frappe.permissions import setup_custom_perms, std_rights

MANAGER = "Shop Manager"
CASHIER = "Cashier"
STOCK = "Inventory Manager"
ACCOUNTANT = "Accountant"
SHOP_ROLES = (MANAGER, CASHIER, STOCK, ACCOUNTANT)
BUSINESS_REPORTS = (
	"Sales Register", "Item-wise Sales Register", "POS Register", "Purchase Register",
	"Item-wise Purchase Register", "Customer Ledger Summary", "Supplier Ledger Summary",
	"Accounts Receivable", "Accounts Payable", "Gross Profit",
)
STOCK_REPORTS = ("Stock Balance", "Stock Ledger")
FINANCE_REPORTS = ("General Ledger", "Profit and Loss Statement", "Balance Sheet")
SELLING_ROLES = (MANAGER, CASHIER)

VIEW = ("read",)
PICK = ("select",)
EDIT = ("read", "create", "write")
DRAFT = (*EDIT, "print")
REPORT = ("read", "print", "report", "export")
MANAGER_STOCK_ACCESS = {
	"Item": (*REPORT, "create", "write"),
	"Item Price": (*REPORT, "create", "write"),
	"Item Group": EDIT,
	"Brand": EDIT,
	"UOM": EDIT,
	"Stock Entry": DRAFT,
	"Stock Reconciliation": DRAFT,
	"Stock Entry Type": PICK,
}

# The submit and cancel permissions on stock, sales, and accounting vouchers are
# granted with their workflows. Within the shop shell M1 can prepare those drafts.
ACCESS = {
	"Item": {CASHIER: VIEW, STOCK: EDIT},
	"Item Group": {CASHIER: VIEW, STOCK: EDIT},
	"Brand": {STOCK: EDIT},
	"UOM": {CASHIER: PICK, STOCK: EDIT},
	"Item Price": {CASHIER: VIEW, STOCK: EDIT},
	"Price List": {MANAGER: VIEW, CASHIER: PICK, STOCK: VIEW},
	"Warehouse": {MANAGER: VIEW, CASHIER: PICK, STOCK: VIEW, ACCOUNTANT: PICK},
	"Stock Entry": {STOCK: DRAFT},
	"Stock Reconciliation": {STOCK: DRAFT},
	"Customer": {MANAGER: EDIT, CASHIER: EDIT, ACCOUNTANT: VIEW},
	"Customer Group": {MANAGER: VIEW, CASHIER: PICK, ACCOUNTANT: PICK},
	"Supplier": {MANAGER: EDIT, STOCK: PICK, ACCOUNTANT: VIEW},
	"Supplier Group": {MANAGER: PICK, ACCOUNTANT: PICK},
	"Contact": {MANAGER: EDIT},
	"Address": {MANAGER: EDIT},
	"Sales Invoice": {MANAGER: (*DRAFT, "report", "export"), CASHIER: DRAFT, ACCOUNTANT: REPORT},
	"Purchase Order": {MANAGER: DRAFT, STOCK: VIEW, ACCOUNTANT: VIEW},
	"Purchase Receipt": {MANAGER: DRAFT, STOCK: DRAFT, ACCOUNTANT: VIEW},
	"Purchase Invoice": {MANAGER: DRAFT, ACCOUNTANT: REPORT},
	"POS Profile": {MANAGER: VIEW, CASHIER: VIEW, ACCOUNTANT: PICK},
	"POS Opening Entry": {MANAGER: (*EDIT, "submit"), CASHIER: (*EDIT, "submit"), ACCOUNTANT: VIEW},
	"POS Closing Entry": {MANAGER: DRAFT, CASHIER: DRAFT, ACCOUNTANT: DRAFT},
	"POS Invoice": {MANAGER: VIEW, ACCOUNTANT: VIEW},
	"Company": dict.fromkeys(SHOP_ROLES, PICK),
	"Currency": dict.fromkeys(SHOP_ROLES, PICK),
	"Cost Center": dict.fromkeys(SHOP_ROLES, PICK),
	"Mode of Payment": {MANAGER: PICK, CASHIER: PICK, ACCOUNTANT: VIEW},
	"Account": {MANAGER: PICK, CASHIER: PICK, STOCK: PICK, ACCOUNTANT: REPORT},
	"Bank Account": {ACCOUNTANT: VIEW},
	"Payment Entry": {ACCOUNTANT: (*DRAFT, "submit")},
	"Journal Entry": {ACCOUNTANT: DRAFT},
	"GL Entry": {ACCOUNTANT: REPORT},
	"Bin": {MANAGER: VIEW, STOCK: VIEW},
}

for doctype, actions in MANAGER_STOCK_ACCESS.items():
	ACCESS.setdefault(doctype, {})[MANAGER] = actions


def ensure_base_permission(doctype, role, actions):
	key = {"parent": doctype, "role": role, "permlevel": 0, "if_owner": 0}
	name = frappe.db.get_value("Custom DocPerm", key, "name")
	if not name:
		name = frappe.get_doc(
			doctype="Custom DocPerm",
			parenttype="DocType",
			parentfield="permissions",
			**key,
			**{action: int(action in actions) for action in std_rights},
		).insert().name
	return name


def install_roles():
	for role in SHOP_ROLES:
		if not frappe.db.exists("Role", role):
			frappe.get_doc(doctype="Role", role_name=role, desk_access=1).insert()
		if not frappe.db.exists("Role Profile", role):
			frappe.get_doc(doctype="Role Profile", role_profile=role, roles=[{"role": role}]).insert()

	for doctype, rules in ACCESS.items():
		setup_custom_perms(doctype)
		for role, actions in rules.items():
			ensure_base_permission(doctype, role, actions)
		frappe.clear_cache(doctype=doctype)

	add_entry_roles("Page", "point-of-sale", SELLING_ROLES)
	add_entry_roles("Report", "Sales Register", (MANAGER, ACCOUNTANT))
	add_entry_roles("Report", "General Ledger", (ACCOUNTANT,))
	grant_gross_profit_report()
	grant_stock_balance_report()
	grant_party_balance_reports()
	grant_standard_reports()


def grant_standard_reports():
	for doctype, roles in (("POS Invoice", (MANAGER, ACCOUNTANT)), ("Stock Ledger Entry", (STOCK,))):
		setup_custom_perms(doctype)
		for role in roles:
			name = ensure_base_permission(doctype, role, ("read", "report"))
			frappe.db.set_value("Custom DocPerm", name, {"read": 1, "report": 1})
		frappe.clear_cache(doctype=doctype)
	for reports, roles in (
		(BUSINESS_REPORTS, (MANAGER, ACCOUNTANT)),
		(STOCK_REPORTS, (MANAGER, STOCK, ACCOUNTANT)),
		(FINANCE_REPORTS, (ACCOUNTANT,)),
	):
		for report in reports:
			add_entry_roles("Report", report, roles)


def grant_party_balance_reports():
	setup_custom_perms("Journal Entry")
	journal_perm = ensure_base_permission("Journal Entry", MANAGER, VIEW)
	frappe.db.set_value("Custom DocPerm", journal_perm, "read", 1)
	frappe.clear_cache(doctype="Journal Entry")
	name = ensure_base_permission("Purchase Invoice", MANAGER, DRAFT)
	frappe.db.set_value("Custom DocPerm", name, "report", 1)
	frappe.clear_cache(doctype="Purchase Invoice")
	for report in ("Accounts Receivable", "Accounts Payable"):
		add_entry_roles("Report", report, (MANAGER, ACCOUNTANT))


def grant_stock_balance_report():
	setup_custom_perms("Stock Ledger Entry")
	for role in (MANAGER, ACCOUNTANT):
		name = ensure_base_permission("Stock Ledger Entry", role, ("read", "report"))
		frappe.db.set_value("Custom DocPerm", name, {"read": 1, "report": 1})
	frappe.clear_cache(doctype="Stock Ledger Entry")
	add_entry_roles("Report", "Stock Balance", (MANAGER, ACCOUNTANT))


def grant_gross_profit_report():
	add_entry_roles("Report", "Gross Profit", (MANAGER, ACCOUNTANT))


def add_entry_roles(doctype, name, roles):
	# Desk prefers Custom Role rows to the shipped roles when building navigation.
	# Copy shipped rows for an uncustomised entry so its existing users retain access.
	entry = frappe.get_doc(doctype, name)
	field = doctype.lower()
	custom_name = frappe.db.get_value("Custom Role", {field: name}, "name")
	if custom_name:
		permission = frappe.get_doc("Custom Role", custom_name)
	else:
		permission = frappe.get_doc(
			{"doctype": "Custom Role", field: name, "roles": [{"role": row.role} for row in entry.roles]}
		)
	existing = {row.role for row in permission.roles}
	for role in roles:
		if role not in existing:
			permission.append("roles", {"role": role})
	if permission.is_new() or len(existing) != len(permission.roles):
		permission.save()
