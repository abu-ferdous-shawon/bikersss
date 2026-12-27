import frappe
from frappe import _
from frappe.desk.query_report import run as run_report
from frappe.utils import getdate

from bikeparts.bikeparts.report.shop_expense_totals.shop_expense_totals import execute as expense_totals
from bikeparts.navigation import can_open_route
from bikeparts.shop_roles import ACCOUNTANT, MANAGER


@frappe.whitelist()
def invoice_totals(period="Today"):
	frappe.only_for([MANAGER, ACCOUNTANT, "System Manager"])
	end = getdate()
	start = {"Today": end, "Month": end.replace(day=1), "Year": end.replace(month=1, day=1)}.get(period)
	if not start:
		frappe.throw(_("Choose Today, Month or Year."))
	company = frappe.db.get_single_value("Shop Settings", "company")
	if not company:
		frappe.throw(_("Set the company in Shop Settings first."))
	filters = {"company": company, "docstatus": 1, "posting_date": ["between", [start, end]]}
	rows = []
	for doctype in ("Sales Invoice", "Purchase Invoice"):
		if frappe.has_permission(doctype, "read"):
			total = frappe.get_list(doctype, filters=filters, fields=[{"SUM": "base_net_total", "as": "amount"}],
				order_by=None)
			rows.append({"doctype": doctype, "amount": total[0].amount or 0})
	data = {"filters": filters, "rows": rows}
	if can_open_route(["query-report", "Shop Expense Totals"]):
		report_filters = {"from_date": start, "to_date": end}
		_, categories = expense_totals(report_filters)
		data["expenses"] = {"amount": sum(row.amount for row in categories), "filters": report_filters}
	if can_open_route(["query-report", "Gross Profit"]):
		profit_filters = dict(company=company, from_date=start, to_date=end, group_by="Invoice",
			include_returned_invoices=1)
		result = run_report("Gross Profit", filters=profit_filters, ignore_prepared_report=True)
		# Use the visible item lines, excluding invoice subtotals and bundled components.
		total = sum(row["gross_profit"] or 0 for row in result["result"] if row.get("indent") == 1)
		data["gross_profit"] = {"amount": total, "filters": profit_filters}
	if can_open_route(["query-report", "Stock Balance"]):
		stock_filters = dict(company=company, from_date=start, to_date=end, include_zero_stock_items=1)
		result = run_report("Stock Balance", filters=stock_filters, ignore_prepared_report=True, are_default_filters=False)
		total = sum(row["bal_val"] for row in result["result"] if isinstance(row, dict) and row.get("warehouse"))
		data["stock_value"] = {"amount": total, "filters": stock_filters}
	for key, report, party_type in (
		("receivables", "Accounts Receivable", "Customer"),
		("payables", "Accounts Payable", "Supplier"),
	):
		if can_open_route(["query-report", report]):
			balance_filters = dict(company=company, report_date=end, party_type=party_type)
			result = run_report(
				report, filters=balance_filters, ignore_prepared_report=True, are_default_filters=False
			)
			total = sum(
				row["outstanding"] for row in result["result"] if isinstance(row, dict) and row.get("voucher_no")
			)
			data[key] = {"amount": total, "filters": balance_filters}
	return data
