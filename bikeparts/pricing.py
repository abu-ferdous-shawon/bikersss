from math import isfinite

import frappe
from frappe import _
from frappe.utils import getdate

from bikeparts.setup import BUYING, RETAIL, WHOLESALE

PRICE_LISTS = {"buying": BUYING, "retail": RETAIL, "wholesale": WHOLESALE}


@frappe.whitelist(methods=["GET"])
def get_product_prices(item_name: str) -> dict[str, float]:
	item = frappe.get_doc("Item", item_name, check_permission="write")
	frappe.has_permission("Item Price", "read", throw=True)
	from bikeparts.purchases import latest_receipt_cost

	prices = {
		tier: frappe.get_doc("Item Price", name, check_permission="read").price_list_rate
		for tier, price_list in PRICE_LISTS.items()
		if (name := get_base_price(item, price_list))
	}

	if frappe.has_permission("Purchase Receipt", "read"):
		cost = latest_receipt_cost(item.name)
		if cost is not None:
			prices["receipt_cost"] = cost
	return prices


@frappe.whitelist(methods=["POST"])
def save_product_prices(
	item_name: str,
	buying: float | None = None,
	retail: float | None = None,
	wholesale: float | None = None,
) -> None:
	item = frappe.get_doc("Item", item_name, for_update=True, check_permission="write")
	prices = {
		tier: rate
		for tier, rate in (("buying", buying), ("retail", retail), ("wholesale", wholesale))
		if rate is not None
	}
	if not prices:
		frappe.throw(_("Enter at least one buying, retail, or wholesale price."))
	if any(not isfinite(rate) or rate < 0 for rate in prices.values()):
		frappe.throw(_("Enter a price of zero or higher."))

	save_point = "bikeparts_product_prices"
	frappe.db.savepoint(save_point)
	try:
		for tier, rate in prices.items():
			price_list = PRICE_LISTS[tier]
			if not frappe.db.exists("Price List", {"name": price_list, "enabled": 1, "currency": "BDT"}):
				frappe.throw(_("Enable the {0} price list and set its currency to BDT.").format(price_list))

			name = get_base_price(item, price_list)
			if name:
				price = frappe.get_doc("Item Price", name, check_permission="write")
				price.price_list_rate = rate
				price.save()
			else:
				frappe.get_doc(
					doctype="Item Price",
					item_code=item.name,
					price_list=price_list,
					uom=item.stock_uom,
					price_list_rate=rate,
				).insert()
	except Exception:
		frappe.db.rollback(save_point=save_point)
		raise
	else:
		frappe.db.release_savepoint(save_point)


def get_base_price(item, price_list):
	"""Find the effective stock-unit price without a party, batch, quantity or expiry."""
	today = getdate()
	rows = frappe.get_all(
		"Item Price",
		filters={
			"item_code": item.name,
			"price_list": price_list,
			"uom": item.stock_uom,
			"customer": ["is", "not set"],
			"supplier": ["is", "not set"],
			"batch_no": ["is", "not set"],
			"valid_upto": ["is", "not set"],
			"packing_unit": ["is", "not set"],
		},
		or_filters=[["valid_from", "is", "not set"], ["valid_from", "<=", today]],
		pluck="name",
		limit=2,
	)
	if len(rows) > 1:
		frappe.throw(_("There is more than one general price in {0}. Review the Item Price records.").format(price_list))
	return rows[0] if rows else None
