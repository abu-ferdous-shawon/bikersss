from math import isfinite

import frappe
from frappe import _
from frappe.utils import today

from bikeparts.setup import BUYING


def defaults():
	shop = frappe.get_cached_doc("Shop Settings")
	return {
		"company": shop.company,
		"currency": "BDT",
		"buying_price_list": BUYING,
		"set_warehouse": frappe.get_cached_value("POS Profile", shop.pos_profile, "warehouse") if shop.pos_profile else None,
		"schedule_date": today(),
	}


@frappe.whitelist(methods=["GET"])
def order_defaults():
	frappe.has_permission("Purchase Order", "create", throw=True)
	return defaults()


@frappe.whitelist(methods=["POST"])
def save_order(supplier: str, schedule_date: str, products: list[dict] | str) -> str:
	frappe.has_permission("Purchase Order", "create", throw=True)
	if isinstance(products, str):
		products = frappe.parse_json(products)
	if not isinstance(products, list) or not products or not schedule_date:
		frappe.throw(_("Choose a delivery date and add a product."))
	order = frappe.get_doc(doctype="Purchase Order", supplier=supplier, **defaults())
	order.schedule_date = schedule_date
	for product in products:
		try:
			qty = float(product["qty"])
			rate = float(product["rate"])
		except (KeyError, TypeError, ValueError):
			frappe.throw(_("Choose a product, a positive quantity and a valid price."))
		if not product.get("item_code") or not isfinite(qty) or qty <= 0 or not isfinite(rate) or rate < 0:
			frappe.throw(_("Choose a product, a positive quantity and a valid price."))
		order.append("items", {"item_code": product["item_code"], "qty": qty, "rate": rate})
	return order.insert().name


def prepare_order(doc, method=None):
	values = defaults()
	if doc.company and doc.company != values["company"]:
		return
	for field, value in values.items():
		if not doc.get(field):
			doc.set(field, value)
	for row in doc.items:
		row.schedule_date = row.schedule_date or doc.schedule_date
		row.warehouse = row.warehouse or doc.set_warehouse


def validate_posting(doc, method=None):
	if doc.company != frappe.get_cached_doc("Shop Settings").company:
		return
	if doc.is_return and not doc.return_against:
		frappe.throw(_("Choose the original document before returning products."))
	for row in doc.items:
		if not row.item_code or not frappe.get_cached_value("Item", row.item_code, "is_stock_item"):
			continue
		if doc.doctype == "Purchase Invoice":
			if doc.update_stock or (not doc.is_return and not (row.purchase_receipt and row.pr_detail)):
				frappe.throw(_("Create the supplier bill from received goods."))
		elif not doc.is_return and not (row.purchase_order and row.purchase_order_item):
			frappe.throw(_("Receive these products from a supplier order."))


def latest_receipt_cost(item_code):
	"""Read the most recent accessible receipt line in posting order."""
	rows = frappe.get_list(
		"Purchase Receipt",
		filters=[
			["company", "=", frappe.get_cached_doc("Shop Settings").company],
			["docstatus", "=", 1],
			["is_return", "=", 0],
			["items.item_code", "=", item_code],
			["items.qty", ">", 0],
		],
		fields=["items.base_net_rate as rate", "items.conversion_factor as factor"],
		# Sort equal posting times deterministically, including repeated product lines.
		order_by="posting_date desc, posting_time desc, creation desc, items.idx desc",
		limit=1,
	)
	return rows[0].rate / rows[0].factor if rows else None
