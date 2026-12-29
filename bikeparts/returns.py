import math

import frappe
from frappe import _
from frappe.utils import date_diff, flt, today
from erpnext.accounts.doctype.sales_invoice.sales_invoice import get_mode_of_payment_account
from erpnext.controllers.sales_and_purchase_return import make_return_doc

from bikeparts.counter import is_counter_bill
from bikeparts.inventory import damaged_warehouse
from bikeparts.setup import WALK_IN
from bikeparts.shop_roles import MANAGER, SELLING_ROLES


def original_bill(name, lock=False):
	if frappe.session.user != "Administrator" and not set(SELLING_ROLES).intersection(frappe.get_roles()):
		frappe.throw(_("Ask a cashier to open the return."), frappe.PermissionError)
	doc = frappe.get_doc("Sales Invoice", name, for_update=lock)
	doc.check_permission("read")
	frappe.has_permission("Sales Invoice", "submit", throw=True)
	if doc.docstatus != 1 or doc.is_return or not is_counter_bill(doc) or not doc.update_stock:
		frappe.throw(_("Choose a submitted counter bill."))
	return doc


@frappe.whitelist()
def options(name: str):
	original_bill(name)
	doc = make_return_doc("Sales Invoice", name)
	return [dict(row=r.sales_invoice_item, product=r.item_name, code=r.item_code, uom=r.uom, available=-r.qty)
		for r in doc.items if r.qty < 0]


@frappe.whitelist(methods=["POST"])
def prepare(name: str, lines: list | str, reason: str, refund: str, post: bool = False):
	bill = original_bill(name, lock=post)
	lines = frappe.parse_json(lines)
	if not isinstance(lines, list) or not all(isinstance(line, dict) for line in lines):
		frappe.throw(_("Enter a quantity to return."))
	if not reason.strip() or refund not in ("Cash", "Customer Credit"):
		frappe.throw(_("Choose a refund method and enter a return reason."))
	if refund == "Customer Credit" and bill.customer in (WALK_IN, frappe.get_cached_value("POS Profile", bill.pos_profile, "customer")):
		frappe.throw(_("Choose cash for a walk-in customer."))
	doc = make_return_doc("Sales Invoice", name)
	mapped = {r.sales_invoice_item: r for r in doc.items}
	source = {r.name: r for r in bill.items}
	doc.set("items", [])
	for line in lines:
		row = mapped.pop(line.get("row"), None)
		qty = flt(line.get("qty"))
		if (not row or not math.isfinite(qty) or qty <= 0 or qty > -row.qty
			or flt(line.get("available")) != -row.qty):
			frappe.throw(_("Reopen the return and check the remaining quantities."))
		row.qty = -qty
		row.warehouse = damaged_warehouse(bill.company) if line.get("damaged") else source[row.sales_invoice_item].warehouse
		if not row.warehouse:
			frappe.throw(_("Set up the damaged warehouse first."))
		doc.append("items", row)
		row.idx = len(doc.items)
	if not doc.items:
		frappe.throw(_("Enter a quantity to return."))
	# Allocate fixed bill-level discounts and actual charges to the selected goods.
	selected = sum(flt(source[r.sales_invoice_item].amount) * -r.qty * r.conversion_factor
		/ source[r.sales_invoice_item].stock_qty for r in doc.items)
	share = selected / bill.total if bill.total else 1
	if not bill.additional_discount_percentage:
		doc.discount_amount = -flt(bill.discount_amount * share, doc.precision("discount_amount"))
	for tax, original in zip(doc.taxes, bill.taxes):
		if tax.charge_type == "Actual":
			tax.tax_amount = -flt(original.tax_amount * share, tax.precision("tax_amount"))
	doc.set("payments", [])
	doc.paid_amount = doc.base_paid_amount = doc.change_amount = doc.base_change_amount = 0
	doc.write_off_amount = doc.base_write_off_amount = 0
	doc.shop_return_reason = reason.strip()
	doc.shop_refund_method = refund
	doc.update_outstanding_for_self = int(refund == "Customer Credit" and bill.outstanding_amount <= 0)
	doc.calculate_taxes_and_totals()
	amount = -(doc.rounded_total or doc.grand_total)
	if amount < 0:
		frappe.throw(_("Check the refund amount."))
	returned = frappe.db.get_values("Sales Invoice", {"return_against": name, "docstatus": 1, "is_return": 1},
		["grand_total", "rounded_total"], as_dict=True, for_update=post)
	if refund == "Cash":
		remaining = (bill.rounded_total or bill.grand_total) + sum(r.rounded_total or r.grand_total for r in returned)
		if amount > flt(remaining - max(0, bill.outstanding_amount), doc.precision("grand_total")):
			frappe.throw(_("Use customer credit for unpaid goods."))
		doc.append("payments", dict(mode_of_payment="Cash", type="Cash", amount=-amount,
			**get_mode_of_payment_account("Cash", bill.company)))
		doc.paid_amount = doc.base_paid_amount = -amount
	if not post:
		return amount
	limit, days = approval_limits()
	total_returned = abs(doc.grand_total) + sum(abs(row.grand_total) for row in returned)
	requires_approval = flt(total_returned, doc.precision("grand_total")) > limit or date_diff(today(), bill.posting_date) > days
	if requires_approval:
		if frappe.session.user != "Administrator" and MANAGER not in frappe.get_roles():
			frappe.throw(_("Ask a shop manager to submit this return."), frappe.PermissionError)
	doc.flags.shop_return = _POSTING
	doc.insert().submit()
	if requires_approval:
		doc.add_comment("Info", _("Exceptional return approved."))
	return doc.name


_POSTING = object()


def approval_limits():
	settings = frappe.get_single("Shop Settings")
	return settings.return_approval_amount, settings.return_approval_days


def validate_return(doc):
	if doc.flags.shop_return is not _POSTING:
		frappe.throw(_("Open the original counter bill and choose Return Goods."))
