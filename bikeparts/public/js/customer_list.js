(() => {
	const settings = frappe.listview_settings.Customer || {};
	const originalOnload = settings.onload;
	frappe.listview_settings.Customer = {
		...settings,
		onload(listview) {
			originalOnload?.call(this, listview);
			if (!frappe.boot.bikeparts_tiles?.some((tile) => tile.id === "customers")) return;
			$(listview.page.wrapper).addClass("bikeparts-shop-actions");
			listview.page.set_title(__("Customers", null, "Bike Shop"));
			if (!listview.can_create || frappe.boot.read_only || frappe.router.doctype_layout) return;
			const register = () => {
				const maySetLimit = frappe.user.has_role("Shop Manager") || frappe.user.has_role("System Manager");
				const dialog = new frappe.ui.Dialog({
					title: __("Add Customer"),
					fields: [
						{ fieldname: "customer_name", label: __("Customer Name"), fieldtype: "Data", reqd: 1 },
						{ fieldname: "price_tier", label: __("Price Tier"), fieldtype: "Select", options: [
							{ value: "retail", label: __("Retail") },
							{ value: "wholesale", label: __("Wholesale") },
						], default: "retail", reqd: 1 },
						{ fieldname: "mobile", label: __("Mobile Number"), fieldtype: "Data", options: "Phone" },
						{ fieldname: "email", label: __("Email"), fieldtype: "Data", options: "Email" },
						...(maySetLimit ? [
							{ fieldname: "credit_limit", label: __("Credit Limit (BDT)"), fieldtype: "Currency", options: "BDT" },
						] : []),
					],
					primary_action_label: __("Save Customer"),
					async primary_action(values) {
						dialog.disable_primary_action();
						try {
							const fields = Object.fromEntries(Object.entries(values).filter(([, value]) => value != null));
							const name = await frappe.xcall("bikeparts.customers.register_customer", fields);
							dialog.hide();
							frappe.show_alert({ message: __("Customer saved."), indicator: "green" });
							frappe.set_route("Form", "Customer", name);
						} catch {
							// Desk shows validation errors.
						} finally {
							dialog.enable_primary_action();
						}
					},
				});
				dialog.show();
			};
			listview.settings = { ...listview.settings, primary_action: register };
			listview.page.set_primary_action(__("Add Customer"), register, "plus");
		},
	};
})();
