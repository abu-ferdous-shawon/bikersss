(() => {
	const settings = frappe.listview_settings.Item;
	const standardOnload = settings.onload;

	settings.onload = function (listview) {
		standardOnload?.call(this, listview);

		const shopUser = frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "stock");
		if (!shopUser || frappe.router.doctype_layout) return;

		listview.page.set_title(__("Products"));
		const actions = $("<div>", { class: "d-flex flex-wrap mb-3" }).prependTo(listview.page.main);
		const addAction = (label, onClick) =>
			frappe.ui.button({ label, variant: "outline", css_class: "mr-2 mb-2" })
				.appendTo(actions).on("click", onClick);
		addAction(__("Low Stock"), showStockAlerts);
		for (const [doctype, label, action] of [
			["Stock Reconciliation", __("Count Stock"), "count"],
			["Stock Entry", __("Move Damaged Stock"), "damage"],
			["Stock Entry", __("Write Off Lost or Scrapped Stock"), "loss"],
		]) {
			if (frappe.model.can_create(doctype) && !frappe.boot.read_only) {
				addAction(label, () => showStockDraft(label, action));
			}
		}
		for (const doctype of ["Item Group", "Brand", "UOM", "Stock Entry", "Stock Reconciliation"]) {
			if (frappe.model.can_read(doctype)) {
				listview.page.add_menu_item(__(doctype), () => frappe.set_route("List", doctype));
			}
		}
		if (!listview.can_create) return;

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
		listview.page.set_primary_action(__("Add Product"), addProduct, "plus");
	};
	function showStockDraft(title, action) {
		const dialog = new frappe.ui.Dialog({
			title,
			fields: [
				{
					fieldname: "item_code", label: __("Product"), fieldtype: "Link", options: "Item",
					reqd: 1, get_query: () => ({ filters: { disabled: 0, is_stock_item: 1, has_variants: 0 } }),
				},
				{
					fieldname: "quantity", label: action === "count" ? __("Counted Quantity") : __("Quantity"),
					fieldtype: "Float", reqd: 1,
				},
				{ fieldname: "reason", label: __("Reason"), fieldtype: "Small Text", reqd: 1 },
				{
					fieldname: "from_damaged", label: __("Take from Damaged Stock"),
					fieldtype: "Check", hidden: action !== "loss",
				},
			],
			primary_action_label: __("Save Draft"),
			async primary_action(values) {
				dialog.disable_primary_action();
				try {
					const draft = await frappe.xcall("bikeparts.inventory.save_stock_draft", { action, ...values });
					dialog.hide();
					frappe.set_route("Form", draft.doctype, draft.name);
				} catch {
					// Desk displays the validation error.
				} finally {
					dialog.enable_primary_action();
				}
			},
		});
		dialog.show();
	}

	async function showStockAlerts() {
		const rows = await frappe.xcall("bikeparts.inventory.get_stock_alerts", {}, "GET");
		const dialog = new frappe.ui.Dialog({
			title: __("Low Stock"),
			fields: [{ fieldname: "results", fieldtype: "HTML" }],
		});
		const result = dialog.fields_dict.results.$wrapper;
		if (!rows.length) {
			$("<p>").text(__("No low-stock items.")).appendTo(result);
		} else {
			const container = $("<div>", { class: "table-responsive" }).appendTo(result);
			const table = $("<table>", { class: "table" }).appendTo(container);
			const header = $("<tr>").appendTo($("<thead>").appendTo(table));
			for (const title of [__("SKU"), __("Product Name"), __("On Hand"), __("Minimum")]) {
				$("<th>").text(title).appendTo(header);
			}
			const body = $("<tbody>").appendTo(table);
			for (const { sku, product, quantity, minimum } of rows) {
				const row = $("<tr>").appendTo(body);
				for (const value of [sku, product, quantity, minimum]) $("<td>").text(value).appendTo(row);
			}
		}
		dialog.show();
	}
})();
