frappe.ui.form.on("Item", {
	refresh(frm) {
		const prices = frm.get_field("prices_html")?.$wrapper;
		prices?.prev(".bikeparts-price-action").remove();
		const shopUser = frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "stock");
		if (!shopUser || frappe.boot.read_only || frm.is_new() || !frm.has_perm("write")) return;

		frm.add_custom_button(__("Add Barcode"), () => {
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
		});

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
		fields: tiers.map(([fieldname, label]) => ({
			fieldname,
			label,
			fieldtype: "Currency",
			options: "BDT",
			default: current[fieldname],
		})),
		primary_action_label: __("Save Prices"),
		async primary_action(values) {
			const prices = Object.fromEntries(
				Object.entries(values).filter(([, rate]) => rate != null && rate !== "")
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
