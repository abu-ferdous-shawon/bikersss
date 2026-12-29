from bikeparts.shop_roles import ACCOUNTANT, add_entry_roles


def execute():
	add_entry_roles("Report", "Balance Sheet", (ACCOUNTANT,))
