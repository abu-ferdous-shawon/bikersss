import frappe
from frappe import _
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from frappe.permissions import setup_custom_perms
from frappe.utils import cint, flt, strip

from bikeparts.shop_roles import MANAGER, STOCK

APPROVER = "Shop Stock Approver"
DAMAGE = "Shop Damaged Stock"
LOSS = "Shop Lost Stock"
MOVEMENTS = {DAMAGE: "Material Transfer", LOSS: "Material Issue"}


def install():
	create_custom_fields({
		"Item": {"fieldname": "custom_motorcycle_compatibility", "label": "Motorcycle Compatibility",
		         "fieldtype": "Table", "options": "Motorcycle Compatibility", "insert_after": "barcodes"},
		"Stock Reconciliation": {"fieldname": "custom_count_reason", "label": "Count or Adjustment Reason",
		                         "fieldtype": "Small Text", "insert_after": "purpose"},
	})
	if not frappe.db.exists("Role", APPROVER):
		frappe.get_doc(doctype="Role", role_name=APPROVER, desk_access=1).insert()
	for doctype in ("Stock Entry", "Stock Reconciliation"):
		setup_custom_perms(doctype)
		if not frappe.db.exists("Custom DocPerm", {"parent": doctype, "role": APPROVER}):
			frappe.get_doc(doctype="Custom DocPerm", parent=doctype, parenttype="DocType",
			               parentfield="permissions", role=APPROVER, read=1, write=1, submit=1, export=0).insert()
		frappe.clear_cache(doctype=doctype)
	setup_custom_perms("Stock Entry Type")
	if not frappe.db.exists("Custom DocPerm", {"parent": "Stock Entry Type", "role": STOCK}):
		frappe.get_doc(doctype="Custom DocPerm", parent="Stock Entry Type", parenttype="DocType",
		               parentfield="permissions", role=STOCK, select=1, read=0, export=0).insert()
	frappe.clear_cache(doctype="Stock Entry Type")
	setup_stock_masters()


def setup_stock_masters(_wizard_args=None):
	settings = frappe.get_single("Shop Settings")
	if not settings.company or not settings.pos_profile:
		return
	company = frappe.get_doc("Company", settings.company)
	for name, purpose in MOVEMENTS.items():
		if not frappe.db.exists("Stock Entry Type", name):
			frappe.get_doc(doctype="Stock Entry Type", purpose=purpose).insert(set_name=name)
	if not damaged_warehouse(company.name):
		source = frappe.get_cached_value("POS Profile", settings.pos_profile, "warehouse")
		parent = frappe.get_cached_value("Warehouse", source, "parent_warehouse")
		frappe.get_doc(doctype="Warehouse", warehouse_name="Shop Damaged", company=company.name,
		               parent_warehouse=parent).insert()


def damaged_warehouse(company):
	return frappe.db.get_value("Warehouse", {"company": company, "warehouse_name": "Shop Damaged", "is_group": 0})


def validate_item(doc, method=None):
	roles = frappe.get_roles()
	if (
		frappe.session.user != "Administrator"
		and set(roles).intersection((MANAGER, STOCK, APPROVER))
		and cint(doc.allow_negative_stock)
		and doc.has_value_changed("allow_negative_stock")
	):
		frappe.throw(_("Ask the Administrator to enable negative stock."), frappe.PermissionError)

	seen = set()
	for row in doc.get("custom_motorcycle_compatibility") or []:
		row.motorcycle_make = strip(row.motorcycle_make)
		row.motorcycle_model = strip(row.motorcycle_model)
		if not row.motorcycle_make or not row.motorcycle_model:
			frappe.throw(_("Enter the motorcycle make and model."))
		key = row.motorcycle_make.casefold(), row.motorcycle_model.casefold()
		if key in seen:
			frappe.throw(_("This motorcycle make and model is already listed."))
		seen.add(key)


def validate_stock_posting(doc, method=None):
	settings = frappe.get_single("Shop Settings")
	role_used = APPROVER in frappe.get_roles() and frappe.session.user != "Administrator"
	shop_movement = doc.doctype == "Stock Entry" and doc.stock_entry_type in MOVEMENTS
	shop_count = doc.doctype == "Stock Reconciliation" and doc.company == settings.company
	if role_used and not (shop_movement or shop_count):
		frappe.throw(_("This role can submit shop stock counts, damage transfers, and loss entries."), frappe.PermissionError)

	if shop_count and not strip(doc.get("custom_count_reason")):
		frappe.throw(_("Enter a count or adjustment reason."))
	if shop_count or shop_movement:
		from math import isfinite

		shop = get_stock_context()
		for row in doc.items:
			if not isfinite(row.qty) or row.qty < 0 or (shop_movement and not row.qty):
				frappe.throw(_("Enter a valid quantity."))
			source = row.warehouse if shop_count else row.s_warehouse
			allowed = {shop["warehouse"]}
			if shop_movement and doc.stock_entry_type == LOSS and shop["damaged"]:
				allowed.add(shop["damaged"])
			if not source or source not in allowed:
				frappe.throw(_("Choose the shop warehouse."))
	if not shop_movement:
		return
	if doc.company != settings.company:
		frappe.throw(_("Choose the shop company for this stock movement."))
	if not strip(doc.remarks):
		frappe.throw(_("Enter the damage or loss reason in Remarks."))
	if doc.purpose != MOVEMENTS[doc.stock_entry_type] or doc.add_to_transit:
		frappe.throw(_("Use the standard purpose for this shop stock movement."))
	if doc.stock_entry_type == DAMAGE:
		target = damaged_warehouse(doc.company)
		if not target or any(row.t_warehouse != target or row.s_warehouse == target for row in doc.items):
			frappe.throw(_("Move damaged items into the Shop Damaged warehouse."))


@frappe.whitelist(methods=["GET"])
def get_stock_context():
	settings = frappe.get_single("Shop Settings")
	if not settings.pos_profile:
		frappe.throw(_("Set up the shop POS profile first."))
	warehouse = frappe.get_cached_value("POS Profile", settings.pos_profile, "warehouse")
	frappe.has_permission("Warehouse", "select", doc=warehouse, throw=True)
	return {"company": settings.company, "warehouse": warehouse, "damaged": damaged_warehouse(settings.company)}


@frappe.whitelist(methods=["GET"])
def get_stock_alerts():
	frappe.only_for([MANAGER, STOCK, "System Manager"])
	warehouse = get_stock_context()["warehouse"]
	items = frappe.get_list("Item", filters={"disabled": 0, "is_stock_item": 1, "has_variants": 0},
	                        fields=["name", "item_name"], limit=0)
	if not items:
		return []
	skus = [item.name for item in items]
	balances = dict(frappe.get_all("Bin", filters={"warehouse": warehouse, "item_code": ["in", skus]},
	                              fields=["item_code", "actual_qty"], as_list=True))
	minimums = {
		row.parent: flt(row.warehouse_reorder_level)
		for row in frappe.get_all("Item Reorder", filters={"parenttype": "Item", "parentfield": "reorder_levels",
		                          "parent": ["in", skus], "warehouse": warehouse},
		                          fields=["parent", "warehouse_group", "warehouse_reorder_level"])
		if not row.warehouse_group or row.warehouse_group == warehouse
	}
	alerts = []
	for item in items:
		quantity = flt(balances.get(item.name))
		minimum = minimums.get(item.name, 0)
		if quantity <= minimum:
			alerts.append({"sku": item.name, "product": item.item_name, "quantity": quantity, "minimum": minimum})
	return alerts


@frappe.whitelist(methods=["POST"])
def save_stock_draft(action: str, item_code: str, quantity: float, reason: str, from_damaged: bool = False) -> dict:
	from math import isfinite

	if action not in ("count", "damage", "loss"):
		frappe.throw(_("Choose a stock action."))
	if not isfinite(quantity) or quantity < 0 or (action != "count" and quantity == 0):
		frappe.throw(_("Enter a valid quantity."))
	reason = strip(reason)
	if not reason:
		frappe.throw(_("Enter a reason."))
	shop = get_stock_context()
	item = frappe.get_doc("Item", item_code, check_permission="read")
	if action == "count":
		doc = frappe.get_doc(
			doctype="Stock Reconciliation", company=shop["company"], purpose="Stock Reconciliation",
			custom_count_reason=reason,
			items=[{"item_code": item.name, "warehouse": shop["warehouse"], "qty": quantity}],
		)
	else:
		if (action == "damage" or from_damaged) and not shop["damaged"]:
			frappe.throw(_("Set up the Shop Damaged warehouse first."))
		doc = frappe.get_doc(
			doctype="Stock Entry", company=shop["company"], stock_entry_type=DAMAGE if action == "damage" else LOSS,
			remarks=reason, items=[{
				"item_code": item.name, "qty": quantity,
				"s_warehouse": shop["damaged"] if action == "loss" and from_damaged else shop["warehouse"],
				"t_warehouse": shop["damaged"] if action == "damage" else None,
			}],
		)
	doc.insert()
	return {"doctype": doc.doctype, "name": doc.name}


def shop_reorder_row(item, warehouse):
	return next(
		(row for row in item.reorder_levels if row.warehouse == warehouse and row.warehouse_group in (None, "", warehouse)),
		None,
	)


@frappe.whitelist(methods=["GET"])
def get_stock_minimum(item_name: str) -> float:
	item = frappe.get_doc("Item", item_name, check_permission="read")
	row = shop_reorder_row(item, get_stock_context()["warehouse"])
	return flt(row.warehouse_reorder_level) if row else 0


@frappe.whitelist(methods=["POST"])
def set_stock_minimum(item_name: str, minimum: float) -> None:
	from math import isfinite

	if not isfinite(minimum) or minimum < 0:
		frappe.throw(_("Enter a valid quantity."))
	item = frappe.get_doc("Item", item_name, for_update=True, check_permission="write")
	warehouse = get_stock_context()["warehouse"]
	row = shop_reorder_row(item, warehouse)
	if row is None:
		if not minimum:
			return
		row = item.append("reorder_levels", {
			"warehouse": warehouse, "warehouse_reorder_qty": minimum, "material_request_type": "Purchase",
		})
	row.warehouse_reorder_level = minimum
	item.save()
