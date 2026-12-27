import frappe
from frappe import _
from frappe.utils import cint

from bikeparts.shop_roles import install_roles

PROFILE = "Bike Parts Counter"
RETAIL = "Bike Parts Retail"
WHOLESALE = "Bike Parts Wholesale"
BUYING = "Bike Parts Buying"
WALK_IN = "Bike Parts Walk-in"
EXPENSE_CATEGORIES = ("Rent", "Electricity", "Internet", "Salary", "Transport", "Maintenance", "Other")


def install():
	install_roles()
	configure_shop()


def configure_shop(_wizard_args=None):
	if frappe.db.get_single_value("Shop Settings", "company"):
		return

	company = frappe.defaults.get_global_default("company")
	if not company:
		companies = frappe.get_all("Company", {"is_group": 0}, pluck="name", limit=2)
		company = companies[0] if len(companies) == 1 else None
	if not company:
		return
	company = frappe.get_doc("Company", company)
	if company.default_currency != "BDT" or company.is_group:
		return

	setup_locale()
	setup_selling_defaults()
	payments, write_off_account = setup_accounts(company)
	profile_company = frappe.db.get_value("POS Profile", PROFILE, "company")
	if not profile_company:
		warehouse = frappe.db.get_value(
			"Warehouse", {"company": company.name, "warehouse_name": "Stores", "is_group": 0}, "name"
		)
		if not warehouse:
			frappe.throw(_("Create a leaf Stores warehouse for {0}, then run shop setup again.").format(company.name))

		frappe.get_doc(
			doctype="POS Profile",
			name=PROFILE,
			company=company.name,
			currency="BDT",
			print_format="Shop Counter Receipt",
			warehouse=warehouse,
			customer=WALK_IN,
			selling_price_list=RETAIL,
			cost_center=company.cost_center,
			write_off_account=write_off_account,
			write_off_cost_center=company.cost_center,
			write_off_limit=0,
			account_for_change_amount=company.default_cash_account,
			update_stock=1,
			validate_stock_on_save=1,
			allow_rate_change=0,
			allow_discount_change=1,
			allow_partial_payment=1,
			action_on_new_invoice="Always Ask",
			payments=payments,
		).insert(set_name=PROFILE)

	settings = frappe.get_single("Shop Settings")
	settings.company = company.name
	settings.pos_profile = PROFILE if profile_company in (None, company.name) else None
	settings.save()


def setup_locale():
	system = frappe.get_single("System Settings")
	system.update(
		{
			"date_format": "dd-mm-yyyy",
			"time_zone": "Asia/Dhaka",
			"session_expiry": "08:00",
			"enable_password_policy": 1,
			"minimum_password_score": max(3, cint(system.minimum_password_score)),
		}
	)
	system.save()


def setup_selling_defaults():
	for name, buying, selling in ((RETAIL, 0, 1), (WHOLESALE, 0, 1), (BUYING, 1, 0)):
		if not frappe.db.exists("Price List", name):
			frappe.get_doc(
				doctype="Price List", price_list_name=name, currency="BDT", buying=buying, selling=selling,
			).insert()

	for group, price_list in ((RETAIL, RETAIL), (WHOLESALE, WHOLESALE)):
		if not frappe.db.exists("Customer Group", group):
			frappe.get_doc(
				doctype="Customer Group", customer_group_name=group, default_price_list=price_list,
			).insert()

	if not frappe.db.exists("Customer", WALK_IN):
		frappe.get_doc(
			doctype="Customer",
			customer_name=WALK_IN,
			customer_type="Individual",
			customer_group=RETAIL,
			territory=frappe.db.get_single_value("Selling Settings", "territory"),
		).insert(set_name=WALK_IN)

	for name, whole_number in (("Nos", 1), ("Litre", 0), ("Set", 1)):
		if not frappe.db.exists("UOM", name):
			frappe.get_doc(doctype="UOM", uom_name=name, must_be_whole_number=whole_number).insert()


def setup_accounts(company):
	bank_group, expense_group = (
		frappe.db.get_value("Account", {"company": company.name, "account_type": "Bank", "is_group": 1}),
		frappe.db.get_value(
			"Account", {"company": company.name, "account_name": "Indirect Expenses", "is_group": 1}
		),
	)
	if not (company.default_cash_account and company.cost_center and bank_group and expense_group):
		frappe.throw(_("Complete the default cash account, cost center, and account groups for {0}.").format(company.name))

	bank = company.default_bank_account or ensure_account(company.name, bank_group, "Shop Bank", account_type="Bank")
	if not company.default_bank_account:
		company.default_bank_account = bank
		company.save()

	payments = []
	for mode, mode_type, account in (
		("Cash", "Cash", company.default_cash_account),
		("Bank Transfer", "Bank", bank),
		("bKash", "Bank", ensure_account(company.name, bank_group, "Shop bKash", account_type="Bank")),
		("Nagad", "Bank", ensure_account(company.name, bank_group, "Shop Nagad", account_type="Bank")),
	):
		mapping = frappe.get_doc("Mode of Payment", mode) if frappe.db.exists("Mode of Payment", mode) else (
			frappe.get_doc(doctype="Mode of Payment", mode_of_payment=mode, type=mode_type)
		)
		if not any(row.company == company.name for row in mapping.accounts):
			mapping.append("accounts", {"company": company.name, "default_account": account})
			mapping.save()
		payments.append({"mode_of_payment": mapping.name, "default": mode == "Cash"})

	expenses = ensure_account(company.name, expense_group, "Shop Expenses", is_group=1)
	for category in EXPENSE_CATEGORIES:
		ensure_account(company.name, expenses, f"Shop {category}")

	write_off = ensure_account(company.name, expense_group, "Shop POS Write Off")
	return payments, write_off


def ensure_account(company, parent, account_name, **fields):
	existing = frappe.db.get_value("Account", {"company": company, "account_name": account_name}, "name")
	if existing:
		return existing
	return frappe.get_doc(
		doctype="Account", company=company, parent_account=parent, account_name=account_name, **fields,
	).insert().name
