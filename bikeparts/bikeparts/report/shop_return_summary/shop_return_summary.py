import frappe

from bikeparts.reporting import column, date_range, matching_rows


def execute(filters=None):
	filters = filters or {}
	columns = [column("name", "Return", "Link", "Sales Invoice"), column("return_against", "Original Invoice", "Link", "Sales Invoice"),
		column("posting_date", "Date", "Date"), column("customer", "Customer", "Link", "Customer"),
		column("shop_return_reason", "Reason"), column("shop_refund_method", "Refund Method"),
		column("cash", "Cash Refund", "Currency"), column("credit", "Customer Credit", "Currency")]
	rows = frappe.get_list("Sales Invoice", filters={
		"company": frappe.db.get_single_value("Shop Settings", "company"), "is_return": 1, "docstatus": 1,
		"posting_date": ["between", date_range(filters)], "shop_refund_method": ["in", ["Cash", "Customer Credit"]],
	}, fields=["name", "return_against", "posting_date", "customer", "shop_return_reason", "shop_refund_method",
		"base_rounded_total", "base_grand_total"], order_by="posting_date desc, name desc", limit=0)
	for row in rows:
		rounded = row.pop("base_rounded_total")
		grand_total = row.pop("base_grand_total")
		amount = abs(rounded or grand_total)
		row["cash"] = amount if row.shop_refund_method == "Cash" else 0
		row["credit"] = amount if row.shop_refund_method == "Customer Credit" else 0
	return columns, matching_rows(rows, filters.get("search"))
