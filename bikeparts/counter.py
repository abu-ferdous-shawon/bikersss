from html import escape

import frappe
from frappe import _
from frappe.utils import cint, flt
from erpnext.selling.page.point_of_sale.point_of_sale import (
	add_doctype_to_results, get_customer_recent_transactions, get_invoice_filters, get_past_order_list, get_pos_profile_data,
)
from erpnext.stock.get_item_details import get_price_list_rate_for

from bikeparts.setup import PROFILE, RETAIL, WALK_IN, WHOLESALE
from bikeparts.shop_roles import SELLING_ROLES

OVERRIDE = "Shop Price Override"
CANCEL = "Shop Bill Canceller"


def reconcile_drawer(doc, method=None):
	from erpnext.accounts.doctype.pos_closing_entry.pos_closing_entry import get_payments, get_session_invoices
	from frappe.utils import get_datetime, now_datetime

	opening = frappe.get_doc("POS Opening Entry", doc.pos_opening_entry)
	if PROFILE not in (doc.pos_profile, opening.pos_profile):
		return
	if (doc.company, doc.pos_profile, doc.user) != (opening.company, opening.pos_profile, opening.user):
		frappe.throw(_("Select the matching counter opening."))
	if frappe.session.user not in ("Administrator", opening.user) and "System Manager" not in frappe.get_roles():
		frappe.throw(_("Close your own counter session."), frappe.PermissionError)

	doc.period_start_date = opening.period_start_date
	end = get_datetime(doc.period_end_date)
	if end < get_datetime(opening.period_start_date) or end > now_datetime():
		frappe.throw(_("Check the counter closing time."))
	invoices = get_session_invoices(opening.period_start_date, end, opening.pos_profile, opening.user)
	if doc.docstatus == 1:
		status = frappe.db.get_value("POS Opening Entry", opening.name, "status", for_update=True)
		if status != "Open":
			frappe.throw(_("Select the matching counter opening."))
		included = {("Sales Invoice", row.sales_invoice) for row in doc.sales_invoices}
		included.update(("POS Invoice", row.pos_invoice) for row in doc.pos_invoices)
		if included != {(invoice.doctype, invoice.name) for invoice in invoices}:
			frappe.throw(_("Reopen the closing form to refresh this session's bills."))
	opening_amounts = {}
	for detail in opening.balance_details:
		mode = detail.mode_of_payment
		opening_amounts[mode] = opening_amounts.get(mode, 0) + flt(detail.opening_amount)
	expected = opening_amounts.copy()
	for payment in get_payments(invoices):
		mode = payment.mode_of_payment
		expected[mode] = expected.get(mode, 0) + payment.amount
	expected["Cash"] = expected.get("Cash", 0) + flt(doc.shop_drawer_movement)
	rows = {row.mode_of_payment: row for row in doc.payment_reconciliation}
	if len(rows) != len(doc.payment_reconciliation) or rows.keys() - expected.keys():
		frappe.throw(_("Reload the closing entry and check the payment methods."))
	for mode, amount in expected.items():
		row = rows.get(mode) or doc.append("payment_reconciliation", {"mode_of_payment": mode})
		row.opening_amount = opening_amounts.get(mode, 0)
		row.expected_amount = flt(amount, row.precision("expected_amount"))
		row.difference = flt(flt(row.closing_amount) - row.expected_amount, row.precision("difference"))
		if mode == "Cash" and doc.docstatus == 1:
			if not doc.shop_drawer_confirmed or flt(row.closing_amount) < 0:
				frappe.throw(_("Enter the counted cash and confirm the count."))
			if doc.shop_drawer_movement and not (doc.shop_drawer_reference or "").strip():
				frappe.throw(_("Enter the voucher references for other drawer cash."))
			if row.difference and not (doc.shop_drawer_note or "").strip():
				frappe.throw(_("Enter a reason for the cash difference."))


class CounterPriceListMixin:
	def set_pos_fields(self, for_validate=False):
		# ERPNext reapplies the customer default while validating an existing cart.
		tier = self.selling_price_list
		profile = super().set_pos_fields(for_validate)
		if for_validate and is_counter_bill(self) and tier in (RETAIL, WHOLESALE):
			self.selling_price_list = tier
		return profile


def allowed(role):
	return frappe.session.user == "Administrator" or role in frappe.get_roles()


@frappe.whitelist()
def get_profile(pos_profile):
	profile = get_pos_profile_data(pos_profile)
	if pos_profile == PROFILE:
		profile.allow_rate_change = int(allowed(OVERRIDE))
	return profile


@frappe.whitelist()
def past_sales(search_term, status, limit=20):
	if not set(SELLING_ROLES).intersection(frappe.get_roles()) and frappe.session.user != "Administrator":
		return get_past_order_list(search_term, status, limit)
	filters = get_invoice_filters("Sales Invoice", status)
	if status == "Return":
		return []
	if status == "Paid":
		filters["outstanding_amount"] = 0
	filters.update(pos_profile=PROFILE, is_return=0)
	rows = frappe.get_list(
		"Sales Invoice", filters=filters,
		or_filters={field: ["like", f"%{search_term}%"] for field in ("name", "customer", "customer_name")} if search_term else None,
		fields=["name", "grand_total", "currency", "customer", "customer_name", "posting_time", "posting_date"],
		order_by="posting_date desc, posting_time desc", page_length=max(1, min(cint(limit), 100)),
	)
	return add_doctype_to_results("Sales Invoice", rows)


@frappe.whitelist()
def customer_sales(customer):
	if not set(SELLING_ROLES).intersection(frappe.get_roles()) and frappe.session.user != "Administrator":
		return get_customer_recent_transactions(customer)
	return frappe.get_list(
		"Sales Invoice", filters={"customer": customer, "pos_profile": PROFILE, "is_pos": 1, "docstatus": 1},
		fields=["name", "grand_total", "status", "posting_date", "posting_time", "currency"],
		order_by="posting_date desc, posting_time desc", page_length=20,
	)


def set_customer_price_list(doc, method=None):
	if doc.customer_group in (RETAIL, WHOLESALE) and doc.default_price_list in (None, "", RETAIL, WHOLESALE):
		doc.default_price_list = doc.customer_group


def is_counter_bill(doc):
	return doc.is_pos and doc.pos_profile == PROFILE


def validate_sale(doc, method=None):
	if doc.is_return and (is_counter_bill(doc) or (doc.return_against and
		frappe.db.get_value("Sales Invoice", doc.return_against, "pos_profile") == PROFILE)):
		from bikeparts.returns import validate_return
		return validate_return(doc)
	if not is_counter_bill(doc):
		if set(SELLING_ROLES).intersection(frappe.get_roles()) and not allowed("System Manager"):
			frappe.throw(_("Use the shop counter to submit this bill."), frappe.PermissionError)
		return
	profile = frappe.get_cached_doc("POS Profile", PROFILE)
	if doc.is_return or doc.company != profile.company or not doc.update_stock or doc.currency != "BDT":
		frappe.throw(_("Use a regular BDT stock sale at the shop counter."))
	if doc.selling_price_list not in (RETAIL, WHOLESALE) or doc.conversion_rate != 1 or doc.plc_conversion_rate != 1:
		frappe.throw(_("Choose the retail or wholesale BDT price list."))
	total = doc.rounded_total or doc.grand_total
	unpaid = max(flt(doc.outstanding_amount), flt(total - doc.paid_amount + flt(doc.change_amount)))
	if doc.customer in (WALK_IN, profile.customer) and flt(unpaid, doc.precision("paid_amount")) > 0:
		frappe.throw(_("Select a registered customer for a credit sale."))
	modes = {row.mode_of_payment for row in profile.payments}
	if any(row.amount < 0 or row.mode_of_payment not in modes for row in doc.payments):
		frappe.throw(_("Choose a payment method from this counter."))
	limit = flt(frappe.db.get_single_value("Shop Settings", "cashier_discount_limit"))
	basis = doc.net_total if doc.apply_discount_on == "Net Total" else doc.grand_total
	before_discount = flt(basis) + flt(doc.discount_amount)
	bill_percent = max(flt(doc.additional_discount_percentage),
		100 * flt(doc.discount_amount) / before_discount if before_discount > 0 else 0)
	for row in doc.items:
		if row.qty <= 0 or row.warehouse != profile.warehouse or row.rate < 0:
			frappe.throw(_("Use a positive quantity and the counter store."))
		check_rate(doc, row, limit, bill_percent)


def check_rate(doc, row, limit, bill_percent):
	ctx = frappe._dict(
		price_list=doc.selling_price_list, customer=doc.customer, transaction_date=doc.posting_date,
		qty=row.qty, uom=row.uom, stock_uom=row.stock_uom, conversion_factor=row.conversion_factor,
		batch_no=row.batch_no, ignore_party=True,
	)
	list_rate = get_price_list_rate_for(ctx, row.item_code)
	precision = row.precision("rate")
	discount = flt(row.discount_percentage)
	expected = flt(flt(list_rate) * (1 - discount / 100), precision)
	combined = discount + (100 - discount) * bill_percent / 100
	if (list_rate is not None and 0 <= discount <= 100 and round(combined, 8) <= limit
		and flt(row.price_list_rate, precision) == flt(list_rate, precision)
		and flt(row.rate, precision) == expected):
		return
	if not allowed(OVERRIDE):
		frappe.throw(_("Ask a price approver to change this rate."), frappe.PermissionError)
	doc.add_comment("Info", _("Price override for {0}. List {1}, sold at {2}.").format(
		escape(row.item_code), list_rate if list_rate is not None else "—", row.rate,
	) + " " + _("Bill discount: {0}%").format(flt(bill_percent, 4)))


def validate_cancellation(doc, method=None):
	if not is_counter_bill(doc):
		if CANCEL in frappe.get_roles() and not allowed("System Manager"):
			frappe.throw(_("Choose a submitted counter bill."), frappe.PermissionError)
		return
	if not allowed(CANCEL):
		frappe.throw(_("Ask a bill canceller to cancel this sale."), frappe.PermissionError)
	reason = (doc.flags.get("counter_cancel_reason") or "").strip()
	if not reason:
		frappe.throw(_("Enter a cancellation reason."))
	doc.add_comment("Info", _("Cancellation reason: {0}").format(escape(reason)))


@frappe.whitelist(methods=["POST"])
def cancel_bill(name: str, reason: str):
	doc = frappe.get_doc("Sales Invoice", name, for_update=True)
	doc.check_permission("cancel")
	if not is_counter_bill(doc) or doc.is_return or doc.docstatus != 1:
		frappe.throw(_("Choose a submitted counter bill."))
	doc.flags.counter_cancel_reason = reason
	doc.cancel()
