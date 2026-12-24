(() => {
	const orderList = frappe.listview_settings["Purchase Order"];
	const nativeIndicator = orderList.get_indicator;
	orderList.get_indicator = function (doc) {
		if (["Closed", "On Hold", "Delivered"].includes(doc.status)) return nativeIndicator(doc);
		const active = "docstatus,=,1|status,!=,Closed|status,!=,On Hold|status,!=,Delivered";
		if (doc.per_received >= 100) return [__("Received"), "green", active + "|per_received,>=,100"];
		if (doc.per_received > 0) return [__("Partially Received"), "orange", active + "|per_received,>,0|per_received,<,100"];
		return [__("Ordered"), "blue", active + "|per_received,=,0"];
	};

	const nativeOnload = orderList.onload;
	orderList.onload = function (list) {
		if (!frappe.boot.bikeparts_tiles?.some(tile => tile.id === "buy")) return nativeOnload?.call(this, list);
		if (list.can_create) {
			list.settings = {...list.settings, primary_action: newSupplierOrder};
			list.page.set_primary_action(__("New supplier order"), newSupplierOrder, "plus");
		}
		for (const type of ["Purchase Receipt", "Purchase Invoice"]) {
			if (frappe.model.can_read(type)) {
				list.page.add_inner_button(__(type), () => frappe.set_route("List", type));
			}
		}
	};

	function newSupplierOrder() {
		const dialog = new frappe.ui.Dialog({
			title: __("New supplier order"),
			fields: [
				{fieldname: "supplier", label: __("Supplier"), fieldtype: "Link", options: "Supplier", reqd: 1},
				{fieldname: "schedule_date", label: __("Required By"), fieldtype: "Date", default: frappe.datetime.get_today(), reqd: 1},
				{
					fieldname: "products", label: __("Products"), fieldtype: "Table", reqd: 1, in_place_edit: true,
					fields: [
						{fieldname: "item_code", label: __("Product"), fieldtype: "Link", options: "Item", reqd: 1, in_list_view: 1, columns: 5,
							get_query: () => ({filters: {disabled: 0, is_purchase_item: 1}})},
						{fieldname: "qty", label: __("Quantity"), fieldtype: "Float", default: 1, reqd: 1, in_list_view: 1, columns: 2},
						{fieldname: "rate", label: __("Buying Price (BDT)"), fieldtype: "Currency", options: "BDT", reqd: 1, in_list_view: 1, columns: 3},
					],
				},
			],
			primary_action_label: __("Save Draft"),
			async primary_action(values) {
				dialog.disable_primary_action();
				try {
					const name = await frappe.xcall("bikeparts.purchases.save_order", values);
					dialog.hide();
					frappe.set_route("Form", "Purchase Order", name);
				} finally {
					dialog.enable_primary_action();
				}
			},
		});
		dialog.show();
	}
})();
