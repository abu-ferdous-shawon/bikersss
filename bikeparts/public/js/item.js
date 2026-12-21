frappe.ui.form.on("Item", {
	refresh(frm) {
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
	},
});
