import frappe
from frappe import _
from frappe.utils import getdate


def execute(filters=None):
	filters = frappe._dict(filters or {})
	if not filters.from_date or not filters.to_date or getdate(filters.from_date) > getdate(filters.to_date):
		frappe.throw(_("Choose a valid expense date range."))
	conditions = {"docstatus": 1, "posting_date": ["between", [filters.from_date, filters.to_date]]}
	if filters.category:
		conditions["category"] = filters.category
	columns = [
		dict(fieldname="category", label=_("Expense Category"), fieldtype="Link", options="Account", width=240),
		dict(fieldname="amount", label=_("Amount (BDT)"), fieldtype="Currency", width=160),
	]
	rows = frappe.get_list("Shop Expense", filters=conditions, fields=["category", {"SUM": "amount", "as": "amount"}],
		group_by="category", order_by="category", limit_page_length=0)
	return columns, rows
