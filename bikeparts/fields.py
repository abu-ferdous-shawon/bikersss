import frappe
from frappe.custom.doctype.property_setter.property_setter import make_property_setter

KEEP = {
	"Supplier": {
		"details_tab", "supplier_name", "contact_and_address_tab", "supplier_primary_contact",
		"mobile_no", "email_id", "disabled",
	},
	"Stock Entry": {"stock_entry_details_tab", "stock_entry_type", "posting_date", "items", "remarks"},
	"Stock Entry Detail": {"item_code", "qty", "s_warehouse", "t_warehouse"},
	"Stock Reconciliation": {"posting_date", "custom_count_reason", "items"},
	"Stock Reconciliation Item": {"item_code", "warehouse", "qty", "valuation_rate"},
	"Item": {
		"details", "item_code", "item_name", "item_group", "stock_uom", "brand", "image", "disabled",
		"inventory_section", "stock_levels_html", "barcodes", "custom_motorcycle_compatibility",
		"pricing_tab", "prices_html",
	},
	"Customer": {
		"details_tab", "customer_name", "customer_group", "mobile_no", "email_id", "disabled",
		"accounting_tab", "credit_limits",
	},
}


def apply():
	apply_lists()
	make_property_setter("Customer", "customer_type", "default", "Individual", "Text")
	make_property_setter("Customer", "customer_group", "label", "Price Type", "Data")
	for doctype, keep in KEEP.items():
		for df in frappe.get_meta(doctype, cached=False).fields:
			if df.fieldtype in ("Section Break", "Column Break"):
				continue
			hidden = df.fieldname not in keep
			if hidden and df.reqd and not df.default and df.fieldname not in ("company", "naming_series"):
				continue
			make_property_setter(doctype, df.fieldname, "hidden", int(hidden), "Check")
		frappe.clear_cache(doctype=doctype)



LISTS = {
	"Supplier": {"supplier_name", "mobile_no"},
	"Item": {"item_name", "item_code", "item_group", "brand"},
	"Customer": {"customer_name", "customer_group", "mobile_no"},
}

# Desk supplies the record title, document number and status separately.
SHOP_LIST_COLUMNS = {
	"Item": {"item_group", "stock_uom"},
	"Customer": {"customer_group", "mobile_no"},
	"Supplier": {"mobile_no", "email_id"},
	"Sales Invoice": {"posting_date", "grand_total", "outstanding_amount"},
	"POS Invoice": {"posting_date", "grand_total"},
	"Purchase Order": {"transaction_date", "schedule_date", "grand_total"},
	"Purchase Receipt": {"posting_date", "grand_total"},
	"Purchase Invoice": {"posting_date", "bill_no", "grand_total", "outstanding_amount"},
	"Payment Entry": {"posting_date", "payment_type", "paid_amount"},
	"Journal Entry": {"posting_date", "voucher_type", "total_debit"},
	"Shop Expense": {"posting_date", "category", "amount"},
	"Stock Entry": {"posting_date", "from_warehouse", "to_warehouse"},
	"Stock Reconciliation": {"posting_date", "difference_amount"},
	"POS Opening Entry": {"period_start_date", "user", "pos_profile"},
	"POS Closing Entry": {"period_end_date", "user", "grand_total"},
}


def simplify_shop_views():
	branding = {"letter_head", "select_print_heading", "print_heading"}
	trade_extras = branding | {"tc_name", "terms", "shipping_rule", "incoterm", "named_place", "auto_repeat"}
	sales_extras = trade_extras | {
		"utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term",
		"sales_partner", "commission_rate", "total_commission", "subscription",
	}
	hide = {
		"Sales Invoice": sales_extras, "POS Invoice": sales_extras,
		"Purchase Order": trade_extras, "Purchase Receipt": trade_extras,
		"Purchase Invoice": trade_extras | {"subscription"},
		"Payment Entry": branding | {"auto_repeat"}, "Journal Entry": branding | {"auto_repeat"},
		"Stock Entry": branding,
	}
	for parent in ("Sales Invoice", "POS Invoice", "Purchase Order", "Purchase Receipt", "Purchase Invoice"):
		hide[parent + " Item"] = {"page_break", "weight_per_unit", "weight_uom", "total_weight"}
	for doctype in dict.fromkeys((*SHOP_LIST_COLUMNS, *hide)):
		columns = SHOP_LIST_COLUMNS.get(doctype)
		for df in frappe.get_meta(doctype, cached=False).fields:
			if df.fieldname in hide.get(doctype, ()) and not (df.hidden or df.reqd or df.mandatory_depends_on):
				make_property_setter(doctype, df.fieldname, "hidden", 1, "Check")
			if columns is None:
				continue
			show = int(df.fieldname in columns)
			if show != int(df.in_list_view or 0):
				make_property_setter(doctype, df.fieldname, "in_list_view", show, "Check")
		frappe.clear_cache(doctype=doctype)


def apply_lists():
	for doctype, columns in LISTS.items():
		for df in frappe.get_meta(doctype, cached=False).fields:
			show = int(df.fieldname in columns)
			for prop in ("in_list_view", "in_standard_filter"):
				if show or df.get(prop):
					make_property_setter(doctype, df.fieldname, prop, show, "Check")
		frappe.clear_cache(doctype=doctype)
