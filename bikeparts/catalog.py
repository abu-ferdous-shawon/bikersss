import frappe
from frappe import _
from frappe.utils import strip

from bikeparts.inventory import set_stock_minimum
from bikeparts.pricing import save_product_prices


@frappe.whitelist(methods=["POST"])
def add_product(
	sku: str, product_name: str, category: str, unit: str, brand: str | None = None,
	barcode: str | None = None, cost_price: float | None = None, retail_price: float | None = None,
	wholesale_price: float | None = None, minimum_stock: float | None = None,
	image: str | None = None, compatibility: list[dict] | str | None = None,
) -> str:
	if isinstance(compatibility, str):
		compatibility = frappe.parse_json(compatibility)
	sku, product_name = strip(sku), strip(product_name)
	item = frappe.get_doc(
		doctype="Item",
		item_code=sku,
		item_name=product_name,
		item_group=category,
		stock_uom=unit,
		brand=brand,
		image=image,
		custom_motorcycle_compatibility=[{"motorcycle_make": row.get("motorcycle_make"),
			"motorcycle_model": row.get("motorcycle_model")} for row in compatibility or []],
		is_stock_item=1,
		is_purchase_item=1,
		is_sales_item=1,
	)
	item.check_permission("create")

	if not sku or not product_name:
		frappe.throw(_("Enter both a SKU and a product name."))
	if frappe.db.get_value("Item Group", category, "is_group") != 0:
		frappe.throw(_("Choose a category that has no subcategories."))
	if frappe.db.exists("Item", {"item_code": sku}):
		frappe.throw(_("This SKU is already in use. Enter a different SKU."))

	frappe.db.savepoint("bikeparts_add_product")
	try:
		item.insert(set_name=sku)
		if strip(barcode or ""):
			add_barcode(item.name, barcode)
		prices = {"buying": cost_price, "retail": retail_price, "wholesale": wholesale_price}
		if any(rate is not None for rate in prices.values()):
			save_product_prices(item.name, **prices)
		if minimum_stock:
			set_stock_minimum(item.name, minimum_stock)
	except Exception:
		frappe.db.rollback(save_point="bikeparts_add_product")
		raise
	return item.name


@frappe.whitelist(methods=["POST"])
def add_barcode(item_name: str, barcode: str) -> None:
	item = frappe.get_doc("Item", item_name, for_update=True, check_permission="write")
	barcode = strip(barcode)
	if not barcode:
		frappe.throw(_("Scan or enter a barcode."))
	if frappe.db.exists("Item Barcode", {"barcode": barcode}):
		frappe.throw(_("This barcode is already registered. Scan or enter a different barcode."))

	# An empty barcode UOM lets ERPNext use the product's stock unit.
	item.append("barcodes", {"barcode": barcode})
	item.save()
	frappe.db.after_commit.add(lambda: frappe.cache.delete_value(f"erpnext:barcode_scan:{barcode}"))
