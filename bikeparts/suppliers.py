import frappe
from frappe import _
from frappe.utils import flt, strip, validate_email_address


@frappe.whitelist(methods=["POST"])
def register_supplier(supplier_name: str, mobile: str = "", email: str = "", contact_name: str = "") -> str:
	supplier_name, mobile, email = strip(supplier_name), strip(mobile), strip(email)
	contact_name = strip(contact_name)
	supplier = frappe.get_doc(
		doctype="Supplier", supplier_name=supplier_name, mobile_no=mobile, email_id=email
	)
	supplier.check_permission("create")
	if not supplier_name:
		frappe.throw(_("Enter a supplier name."))
	if email:
		validate_email_address(email, throw=True)
	if contact_name and not (mobile or email):
		frappe.throw(_("Enter a mobile number or email for the contact person."))
	supplier.insert()
	if contact_name:
		contact = frappe.get_doc(
			"Contact", frappe.db.get_value("Supplier", supplier.name, "supplier_primary_contact")
		)
		contact.first_name = contact_name
		contact.save()
	return supplier.name


@frappe.whitelist(methods=["GET"])
def get_supplier_activity(supplier_name: str) -> dict:
	supplier = frappe.get_doc("Supplier", supplier_name, check_permission="read")
	company = frappe.db.get_single_value("Shop Settings", "company")
	info = {"company": company}
	if supplier.supplier_primary_contact:
		info["contact_name"] = frappe.db.get_value("Contact", supplier.supplier_primary_contact, "full_name")
	if company and frappe.has_permission("Purchase Invoice", "read"):
		rows = frappe.get_list(
			"Purchase Invoice",
			filters={"supplier": supplier_name, "company": company, "docstatus": 1, "is_return": 0,
				"currency": "BDT", "outstanding_amount": [">", 0]},
			fields=["outstanding_amount"], limit=0,
		)
		info["bill_dues"] = sum(flt(row.outstanding_amount) for row in rows)
	return info