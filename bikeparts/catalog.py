import frappe
from frappe import _
from frappe.utils import strip


@frappe.whitelist(methods=["POST"])
def add_product(sku: str, product_name: str, category: str, unit: str, brand: str | None = None) -> str:
	sku, product_name = strip(sku), strip(product_name)
	item = frappe.get_doc(
		doctype="Item",
		item_code=sku,
		item_name=product_name,
		item_group=category,
		stock_uom=unit,
		brand=brand,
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

	item.insert(set_name=sku)
	return item.name
