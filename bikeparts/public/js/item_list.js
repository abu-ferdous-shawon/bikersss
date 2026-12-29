(() => {
	const settings = frappe.listview_settings.Item;
	const standardOnload = settings.onload;

	settings.onload = function (listview) {
		standardOnload?.call(this, listview);
		const shopUser = frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "products");
		if (!shopUser || frappe.router.doctype_layout) return;

		frappe.require("/assets/bikeparts/css/products.css");
		$(listview.page.wrapper).addClass("bikeparts-catalog");
		listview.page.set_title(__("Products"));
		if (frappe.boot.bikeparts_tiles.some((tile) => tile.id === "stock")) {
			const group = __("Stock Actions");
			listview.page.add_inner_button(__("Low Stock"), () => bikeparts.lowStock(), group);
			for (const [label, action] of [
				[__("Count Stock"), "count"],
				[__("Damaged Stock"), "damage"],
				[__("Lost Stock"), "loss"],
			]) {
				listview.page.add_inner_button(label, () => bikeparts.stockDraft(label, action), group);
			}
		}
		if (!listview.can_create) return;

		const addProduct = () => {
			const money = (fieldname, label) => ({ fieldname, label, fieldtype: "Currency", options: "BDT" });
			const dialog = new frappe.ui.Dialog({
				title: __("Add Product"),
				fields: [
					{ fieldtype: "Section Break", label: __("Product details") },
					{ fieldname: "product_name", label: __("Product Name"), fieldtype: "Data", reqd: 1 },
					{ fieldname: "sku", label: __("SKU"), fieldtype: "Data", reqd: 1 },
					{ fieldname: "barcode", label: __("Barcode"), fieldtype: "Data" },
					{ fieldname: "image", label: __("Image"), fieldtype: "Attach Image" },
					{ fieldname: "category", label: __("Product Category"), fieldtype: "Link", options: "Item Group",
						default: "Products", reqd: 1, get_query: () => ({ filters: { is_group: 0 } }) },
					{ fieldname: "brand", label: __("Brand"), fieldtype: "Link", options: "Brand" },
					{ fieldname: "unit", label: __("Unit of Measure"), fieldtype: "Link", options: "UOM",
						default: "Nos", reqd: 1 },
					{ fieldname: "minimum_stock", label: __("Minimum"), fieldtype: "Float" },
					...(frappe.model.can_create("Item Price") ? [
						{ fieldtype: "Section Break", label: __("Product prices") },
						money("cost_price", __("Buying Price (BDT)")),
						money("retail_price", __("Retail Price (BDT)")),
						money("wholesale_price", __("Wholesale Price (BDT)")),
					] : []),
					{ fieldtype: "Section Break", label: __("Bike fitment") },
					{ fieldname: "compatibility", label: __("Motorcycle Compatibility"), fieldtype: "Table",
						fields: [
							{ fieldname: "motorcycle_make", label: __("Make"), fieldtype: "Data", in_list_view: 1, reqd: 1 },
							{ fieldname: "motorcycle_model", label: __("Model"), fieldtype: "Data", in_list_view: 1, reqd: 1 },
						] },
				],
				primary_action_label: __("Save Product"),
				async primary_action(values) {
					dialog.disable_primary_action();
					try {
						await frappe.xcall("bikeparts.catalog.add_product", values);
						dialog.hide();
						frappe.show_alert({ message: __("Product saved."), indicator: "green" });
						listview.last_args = null;
						listview.refresh_now();
					} finally {
						dialog.enable_primary_action();
					}
				},
			});
			dialog.modal_body.addClass("bikeparts-product-form");
			dialog.show();
		};
		listview.settings = { ...listview.settings, primary_action: addProduct };
		listview.page.set_primary_action(__("Add Product"), addProduct, "plus");
	};
})();
