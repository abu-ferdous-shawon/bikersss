import frappe
from frappe import _
from frappe.utils import getdate


def date_range(filters):
	start, end = filters.get("from_date"), filters.get("to_date")
	if not start or not end or getdate(start) > getdate(end):
		frappe.throw(_("Choose a valid date range."))
	return [getdate(start), getdate(end)]


def matching_rows(rows, search):
	query = (search or "").strip().casefold()
	return [row for row in rows if any(query in str(value).casefold() for value in row.values())]


def column(key, label, kind="Data", options=None):
	return dict(fieldname=key, label=_(label), fieldtype=kind, options=options, width=150)
