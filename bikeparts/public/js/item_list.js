(() => {
	const settings = frappe.listview_settings.Item;
	const standardOnload = settings.onload;

	settings.onload = function (listview) {
		standardOnload?.call(this, listview);

		const shopUser = frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "stock");
		if (!shopUser || !listview.can_create || frappe.router.doctype_layout) return;

		const addProduct = () => {
			const dialog = new frappe.ui.Dialog({
				title: __("Add Product"),
				fields: [
					{ fieldname: "sku", label: __("SKU"), fieldtype: "Data", reqd: 1 },
					{
						fieldname: "product_name",
						label: __("Product Name"),
						fieldtype: "Data",
						reqd: 1,
					},
					{
						fieldname: "category",
						label: __("Product Category"),
						fieldtype: "Link",
						options: "Item Group",
						reqd: 1,
						get_query: () => ({ filters: { is_group: 0 } }),
					},
					{
						fieldname: "unit",
						label: __("Unit of Measure"),
						fieldtype: "Link",
						options: "UOM",
						default: "Nos",
						reqd: 1,
					},
					{
						fieldname: "brand",
						label: __("Brand"),
						fieldtype: "Link",
						options: "Brand",
					},
				],
				primary_action_label: __("Save Product"),
				async primary_action(values) {
					dialog.disable_primary_action();
					try {
						await frappe.xcall("bikeparts.catalog.add_product", values, "POST");
						dialog.hide();
						frappe.show_alert({ message: __("Product saved."), indicator: "green" });
						// Refresh even when the list was fetched just before this save.
						listview.last_args = null;
						listview.refresh_now();
					} catch {
						// Desk displays the server error. Keep the values for correction.
					} finally {
						dialog.enable_primary_action();
					}
				},
			});
			dialog.show();
		};
		listview.settings = { ...listview.settings, primary_action: addProduct };
	};
})();
