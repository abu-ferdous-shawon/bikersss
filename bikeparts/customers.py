from math import isfinite

import frappe
from frappe import _
from frappe.utils import cint, flt, strip, validate_email_address

from bikeparts.setup import RETAIL, WHOLESALE
from bikeparts.shop_roles import MANAGER

CUSTOMER_GROUPS = {"retail": RETAIL, "wholesale": WHOLESALE}


@frappe.whitelist(methods=["POST"])
def register_customer(
	customer_name: str, price_tier: str, mobile: str = "", email: str = "", credit_limit: float | None = None
) -> str:
	customer_name, mobile, email = strip(customer_name), strip(mobile), strip(email)
	if not customer_name or price_tier not in CUSTOMER_GROUPS:
		frappe.throw(_("Enter a customer name and choose Retail or Wholesale."))
	customer = frappe.get_doc(
		doctype="Customer",
		customer_name=customer_name,
		customer_type="Individual",
		customer_group=CUSTOMER_GROUPS[price_tier],
		territory=frappe.db.get_single_value("Selling Settings", "territory"),
		mobile_no=mobile,
		email_id=email,
	)
	customer.check_permission("create")
	if email:
		validate_email_address(email, throw=True)
	if credit_limit is not None:
		frappe.only_for([MANAGER, "System Manager"])
		if not isfinite(credit_limit) or credit_limit < 0:
			frappe.throw(_("Enter a credit limit of zero or higher."))
		company = frappe.db.get_single_value("Shop Settings", "company")
		if not company:
			frappe.throw(_("Set the company in Shop Settings first."))
		customer.append("credit_limits", {"company": company, "credit_limit": credit_limit})

	# ERPNext creates the primary Contact from these fixed fields when saving the Customer.
	# The shop's Customer Create permission authorizes this linked contact only.
	customer.insert(ignore_permissions=True)
	return customer.name


@frappe.whitelist(methods=["GET"])
def get_customer_activity(customer_name: str) -> dict:
	frappe.get_doc("Customer", customer_name, check_permission="read")
	company = frappe.db.get_single_value("Shop Settings", "company")
	info = {"company": company}
	if company and frappe.has_permission("Sales Invoice", "read"):
		filters = {"customer": customer_name, "company": company, "docstatus": 1, "is_return": 0,
		           "currency": "BDT", "outstanding_amount": [">", 0]}
		rows = frappe.get_list("Sales Invoice", filters=filters, fields=["outstanding_amount"], limit=0)
		info["invoice_dues"] = sum(flt(row.outstanding_amount) for row in rows)
	return info
def validate_credit_limit(doc, method=None):
	def limits(customer):
		if not customer:
			return set()
		return {
			(row.company, flt(row.credit_limit), cint(row.get("bypass_credit_limit_check")))
			for row in customer.credit_limits
		}

	if limits(doc) != limits(doc.get_doc_before_save()):
		if not {MANAGER, "System Manager"} & set(frappe.get_roles()):
			frappe.throw(_("Ask the Shop Manager to change the credit limit."), frappe.PermissionError)
