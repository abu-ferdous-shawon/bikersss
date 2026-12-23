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


def apply_lists():
	for doctype, columns in LISTS.items():
		for df in frappe.get_meta(doctype, cached=False).fields:
			show = int(df.fieldname in columns)
			for prop in ("in_list_view", "in_standard_filter"):
				if show or df.get(prop):
					make_property_setter(doctype, df.fieldname, prop, show, "Check")
		frappe.clear_cache(doctype=doctype)