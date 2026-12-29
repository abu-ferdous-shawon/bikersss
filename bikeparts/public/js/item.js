frappe.ui.form.on("Item", {
	refresh(frm) {
		const itemNameField = frm.get_field("item_name")?.$wrapper;
		itemNameField?.next(".bikeparts-product-actions").remove();
		const prices = frm.get_field("prices_html")?.$wrapper;
		prices?.prev(".bikeparts-price-action").remove();
		const shopUser = frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "products");
		$(frm.wrapper).toggleClass("bikeparts-product-form", Boolean(shopUser));
		if (shopUser) frappe.require("/assets/bikeparts/css/products.css");
		if (!shopUser || frappe.boot.read_only || frm.is_new() || !frm.has_perm("write")) return;
		frm.toggle_display("image", true);
		if (frm.doc.barcodes?.length && frm.has_perm("print")) {
			frm.add_custom_button(__("Print Barcode Labels"), () =>
				frappe.utils.print("Item", frm.doc.name, "Shop Barcode Labels", null, frappe.boot.lang));
		}

		const addBarcode = () => {
			if (frm.is_dirty()) {
				frappe.msgprint(__("Save your changes to this product first, then add the barcode."));
				return;
			}

			const itemName = frm.doc.name;
			const dialog = new frappe.ui.Dialog({
				title: __("Add Barcode"),
				fields: [
					{
						fieldname: "barcode",
						fieldtype: "Data",
						label: __("Barcode"),
						description: __("Scan the product barcode or type it."),
						reqd: 1,
					},
				],
				primary_action_label: __("Save Barcode"),
				async primary_action({ barcode }) {
					dialog.disable_primary_action();
					try {
						await frappe.xcall("bikeparts.catalog.add_barcode", {
							item_name: itemName,
							barcode,
						});
						dialog.hide();
						frappe.show_alert({ message: __("Barcode saved."), indicator: "green" });
						if (frm.doc.name === itemName && !frm.is_dirty()) frm.reload_doc();
					} catch {
						// Desk displays the validation error and leaves the barcode available to edit.
					} finally {
						dialog.enable_primary_action();
					}
				},
			});
			dialog.show();
		};
		if (itemNameField) {
			const actions = $("<div>", { class: "bikeparts-product-actions d-flex flex-wrap mb-3" }).insertAfter(itemNameField);
			for (const [label, onClick] of [
				[__("Add Barcode"), addBarcode],
				[__("Set Minimum Stock"), () => showStockMinimum(frm)],
			]) {
				frappe.ui.button({ label, variant: "outline", css_class: "mr-2 mb-2" }).appendTo(actions).on("click", onClick);
			}
		}

		if (prices && frappe.model.can_create("Item Price") && frappe.model.can_write("Item Price")) {
			const action = $("<div>", { class: "bikeparts-price-action mb-3" }).insertBefore(prices);
			frappe.ui
				.button({ label: __("Set Product Prices"), variant: "solid" })
				.appendTo(action)
				.on("click", () => showProductPrices(frm));
		}
	},
});

async function showProductPrices(frm) {
	if (frm.is_dirty()) {
		frappe.msgprint(__("Save your changes to this product first, then set the prices."));
		return;
	}

	const itemName = frm.doc.name;
	let current;
	try {
		current = await frappe.xcall("bikeparts.pricing.get_product_prices", { item_name: itemName }, "GET");
	} catch {
		return;
	}

	const tiers = [
		["buying", __("Buying Price (BDT)")],
		["retail", __("Retail Price (BDT)")],
		["wholesale", __("Wholesale Price (BDT)")],
	];
	const dialog = new frappe.ui.Dialog({
		title: __("Set Product Prices"),
		fields: [
			{
				fieldname: "receipt_cost",
				label: __("Latest receipt cost per stock unit (BDT)"),
				fieldtype: "Currency",
				options: "BDT",
				read_only: 1,
				hidden: current.receipt_cost == null,
				default: current.receipt_cost,
			},
			...tiers.map(([fieldname, label]) => ({
				fieldname, label, fieldtype: "Currency", options: "BDT", default: current[fieldname],
			})),
		],
		primary_action_label: __("Save Prices"),
		async primary_action(values) {
			const prices = Object.fromEntries(
				tiers.map(([key]) => [key, values[key]]).filter(([, rate]) => rate != null && rate !== "")
			);
			dialog.disable_primary_action();
			try {
				await frappe.xcall("bikeparts.pricing.save_product_prices", { item_name: itemName, ...prices });
				dialog.hide();
				frappe.show_alert({ message: __("Product prices saved."), indicator: "green" });
				if (frm.doc.name === itemName && !frm.is_dirty()) frm.reload_doc();
			} catch {
				// Desk shows the server error. Keep the rates available for correction.
			} finally {
				dialog.enable_primary_action();
			}
		},
	});
	dialog.show();
}

async function showStockMinimum(frm) {
	if (frm.is_dirty()) {
		frappe.msgprint(__("Save your changes to this product first."));
		return;
	}
	const itemName = frm.doc.name;
	const minimum = await frappe.xcall("bikeparts.inventory.get_stock_minimum", { item_name: itemName }, "GET");
	const dialog = new frappe.ui.Dialog({
		title: __("Set Minimum Stock"),
		fields: [{ fieldname: "minimum", label: __("Minimum"), fieldtype: "Float", default: minimum, reqd: 1 }],
		primary_action_label: __("Save"),
		async primary_action(values) {
			dialog.disable_primary_action();
			try {
				await frappe.xcall("bikeparts.inventory.set_stock_minimum", { item_name: itemName, minimum: values.minimum });
				dialog.hide();
				frappe.show_alert({ message: __("Minimum stock saved."), indicator: "green" });
				if (frm.doc.name === itemName && !frm.is_dirty()) frm.reload_doc();
			} catch {
				// Desk displays validation errors.
			} finally {
				dialog.enable_primary_action();
			}
		},
	});
	dialog.show();
}
