import frappe
from frappe.utils import add_days, strip_html

from bikeparts.reporting import column, date_range, matching_rows


def execute(filters=None):
	filters = filters or {}
	start, end = date_range(filters)
	company = frappe.db.get_single_value("Shop Settings", "company")
	columns = [column("creation", "Date", "Datetime"), column("owner", "User"),
		column("document_type", "Document Type"), column("document", "Document", "Dynamic Link", "document_type"),
		column("event", "Activity"), column("detail", "Details")]
	rows = []
	for doctype in ("Sales Invoice", "Purchase Invoice", "Purchase Receipt", "Stock Entry", "Stock Reconciliation",
		"Payment Entry", "Journal Entry", "Shop Expense"):
		if not frappe.has_permission(doctype, "read"):
			continue
		scope = {"category.company": company} if doctype == "Shop Expense" else {"company": company}
		for source, reference_type, reference_name in (
			("Comment", "reference_doctype", "reference_name"), ("Version", "ref_doctype", "docname")
		):
			conditions = [[reference_type, "=", doctype], ["creation", ">=", start], ["creation", "<", add_days(end, 1)]]
			fields = ["owner", "creation", reference_name]
			if source == "Comment":
				conditions.append(["comment_type", "in", ["Info", "Submitted", "Cancelled"]])
				fields += ["comment_type", "content"]
			events = frappe.get_all(source, filters=conditions, fields=fields, limit=0)
			if not events:
				continue
			names = list({row[reference_name] for row in events})
			visible = set(frappe.get_list(doctype, filters={**scope, "name": ["in", names]}, pluck="name", limit=0))
			for event in events:
				if event[reference_name] in visible:
					rows.append(dict(creation=event.creation, owner=event.owner, document_type=doctype,
						document=event[reference_name], event=event.get("comment_type") or "Changed",
						detail=strip_html(event.get("content") or "")))
	if frappe.has_permission("Activity Log", "read") and "System Manager" in frappe.get_roles():
		activity = frappe.get_list("Activity Log", filters=[
			["creation", ">=", start], ["creation", "<", add_days(end, 1)]
		], fields=["name", "creation", "user", "operation", "status"], limit=0)
		rows.extend(dict(creation=row.creation, owner=row.user, document_type="Activity Log",
			document=row.name, event=row.operation, detail=row.status) for row in activity)
	rows.sort(key=lambda row: row["creation"], reverse=True)
	return columns, matching_rows(rows, filters.get("search"))
