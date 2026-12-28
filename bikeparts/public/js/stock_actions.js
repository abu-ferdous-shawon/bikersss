frappe.provide("bikeparts");

bikeparts.stockDraft = (title, action) => {
	const dialog = new frappe.ui.Dialog({
		title,
		fields: [
			{ fieldname: "item_code", label: __("Product"), fieldtype: "Link", options: "Item", reqd: 1,
				get_query: () => ({ filters: { disabled: 0, is_stock_item: 1, has_variants: 0 } }) },
			{ fieldname: "quantity", fieldtype: "Float", reqd: 1,
				label: action === "count" ? __("Counted Quantity") : __("Quantity") },
			{ fieldname: "reason", label: __("Reason"), fieldtype: "Small Text", reqd: 1 },
			{ fieldname: "from_damaged", label: __("Take from Damaged Stock"), fieldtype: "Check",
				hidden: action !== "loss" },
		],
		primary_action_label: __("Save Draft"),
		async primary_action(values) {
			dialog.disable_primary_action();
			try {
				const draft = await frappe.xcall("bikeparts.inventory.save_stock_draft", { action, ...values });
				dialog.hide();
				frappe.show_alert({ message: __("Draft saved: {0}", [draft.name]), indicator: "green" });
			} finally {
				dialog.enable_primary_action();
			}
		},
	});
	dialog.show();
};

bikeparts.lowStock = async () => {
	const rows = await frappe.xcall("bikeparts.inventory.get_stock_alerts", {}, "GET");
	bikeparts.showStockAlerts(__("Low Stock"), rows);
};

bikeparts.showStockAlerts = (title, rows) => {
	const dialog = new frappe.ui.Dialog({
		title,
		fields: [{ fieldname: "results", fieldtype: "HTML" }],
	});
	const result = dialog.fields_dict.results.$wrapper;
	if (!rows.length) $("<p>").text(__("No matching items.")).appendTo(result);
	else {
		const table = $("<table>", { class: "table" }).appendTo(result);
		const addRow = (values) => {
			const row = $("<tr>").appendTo(table);
			for (const value of values) $("<td>").text(value).appendTo(row);
		};
		addRow([__("Product Name"), __("On Hand"), __("Minimum")]);
		for (const { product, quantity, minimum } of rows) addRow([product, quantity, minimum]);
	}
	dialog.show();
};
