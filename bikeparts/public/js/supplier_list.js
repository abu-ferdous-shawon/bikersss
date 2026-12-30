(() => {
	const settings = frappe.listview_settings.Supplier || {};
	const originalOnload = settings.onload;
	frappe.listview_settings.Supplier = {
		...settings,
		onload(listview) {
			originalOnload?.call(this, listview);
			if (!frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "suppliers")) return;
			$(listview.page.wrapper).addClass("bikeparts-shop-actions");
			listview.page.set_title(__("Suppliers"));
			if (!listview.can_create) return;
			const register = () => {
				const dialog = new frappe.ui.Dialog({
					title: __("Add Supplier"),
					fields: [
						{ fieldname: "supplier_name", label: __("Supplier Name"), fieldtype: "Data", reqd: 1 },
						{ fieldname: "contact_name", label: __("Contact Person"), fieldtype: "Data" },
						{ fieldname: "mobile", label: __("Mobile Number"), fieldtype: "Data", options: "Phone" },
						{ fieldname: "email", label: __("Email"), fieldtype: "Data", options: "Email" },
					],
					primary_action_label: __("Save Supplier"),
					async primary_action(values) {
						dialog.disable_primary_action();
						try {
							const name = await frappe.xcall("bikeparts.suppliers.register_supplier", values);
							dialog.hide();
							frappe.show_alert({ message: __("Supplier saved."), indicator: "green" });
							frappe.set_route("Form", "Supplier", name);
						} finally {
							dialog.enable_primary_action();
						}
					},
				});
				dialog.show();
			};
			listview.settings = { ...listview.settings, primary_action: register };
			listview.page.set_primary_action(__("Add Supplier"), register, "plus");
		},
	};
})();
