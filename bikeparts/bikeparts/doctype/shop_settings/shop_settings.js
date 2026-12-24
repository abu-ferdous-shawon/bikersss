frappe.ui.form.on("Shop Settings", {
	setup(frm) {
		frm.set_query("pos_profile", () => ({
			filters: { company: frm.doc.company, disabled: 0 },
		}));
	},

	company(frm) {
		if (frm.doc.pos_profile) frm.set_value("pos_profile", "");
	},

	refresh(frm) {
		const call = (method, values, verb = "POST") => frappe.xcall(
			"bikeparts.bikeparts.doctype.shop_settings.shop_settings." + method, values, verb
		);
		function edit(title, fields, question, save) {
			const dialog = new frappe.ui.Dialog({
				title, fields, primary_action_label: __("Save"),
				primary_action(values) {
					frappe.confirm(question, async () => {
						dialog.disable_primary_action();
						try {
							await save(values);
							dialog.hide();
							frappe.show_alert({ message: __("Settings saved."), indicator: "green" });
						} finally {
							dialog.enable_primary_action();
						}
					});
				},
			});
			dialog.show();
		}
		frm.add_custom_button(__("Business Profile"), async () => {
			const data = await call("get_business_options", {}, "GET");
			edit(__("Business Profile"), [
				{ fieldname: "phone", fieldtype: "Data", label: __("Phone"), default: data.phone },
				{ fieldname: "email", fieldtype: "Data", options: "Email", label: __("Email"), default: data.email },
				{ fieldname: "logo", fieldtype: "Attach Image", label: __("Shop Logo"), default: data.logo },
			], __("Save these business details?"), values => call("save_business", values));
		});
		frm.add_custom_button(__("Sales Tax Rates"), async () => {
			const data = await call("get_checkout_options", {}, "GET");
			edit(__("Sales Tax Rates"), [{
				fieldname: "tax", fieldtype: "Link", options: "Sales Taxes and Charges Template",
				label: __("Sales Tax Rates"), default: data.tax, description: __("Leave blank for no checkout tax."),
				get_query: () => ({ filters: { company: frm.doc.company, disabled: 0 } }),
			}], __("Change the tax for future sales?"), values => call("save_checkout", { choice: "tax", value: values.tax || "" }));
		});
		frm.add_custom_button(__("Payment Methods"), async () => {
			const data = await call("get_checkout_options", {}, "GET");
			edit(__("Payment Methods"), [{
				fieldname: "method", fieldtype: "Select", options: data.methods, default: data.default_method,
				label: __("Default Payment Method"), reqd: 1,
			}], __("Change the default payment method?"), values => call("save_checkout", { choice: "payment", value: values.method }));
		});
		frm.add_custom_button(__("Invite Staff"), () => edit(__("Invite Staff"), [
			{ fieldname: "first_name", fieldtype: "Data", label: __("Name"), reqd: 1 },
			{ fieldname: "email", fieldtype: "Data", options: "Email", label: __("Email"), reqd: 1 },
			{ fieldname: "role", fieldtype: "Select", label: __("Staff Role"), reqd: 1,
				options: ["Cashier", "Inventory Manager", "Accountant", "Shop Manager"].map(value => ({ value, label: __(value) })) },
		], __("Send an invitation with this access?"), values => call("invite_staff", values)));
		frm.add_custom_button(__("Download Backups"), () => frappe.set_route("backups"), __("Staff and security"));
		const sections = [
			[__("Shop details"), [
				["Address", __("Shop Address")],
				["Letter Head", __("Shop Logo and Header")],
				["Print Format", __("Invoice and Receipt Layouts")],
				["Document Naming Settings", __("Document Numbers")],
			]],
			[__("Payments and tax"), [
				["POS Profile", __("Checkout Setup")],
				["POS Settings", __("Checkout Options")],
				["Mode of Payment", __("Manage Payment Methods")],
				["Bank Account", __("Bank Accounts")],
				["Sales Taxes and Charges Template", __("Manage Sales Tax Rates")],
				["Purchase Taxes and Charges Template", __("Purchase Tax Rates")],
			]],
			[__("Products and expenses"), [
				["UOM", __("Units")],
				["Item Group", __("Product Categories")],
				["Brand", __("Brands")],
				["Account", __("Accounts and Expense Categories")],
			]],
			[__("Staff and security"), [
				["User", __("Staff Accounts")],
				["Role Profile", __("Staff Roles")],
				["User Permission", __("Staff Access")],
				["System Settings", __("Language and Security Settings")],
			]],
		];
		for (const [section, links] of sections) {
			for (const [doctype, label] of links) {
				if (!frappe.model.can_read(doctype)) continue;
				const view = frappe.model.is_single(doctype) ? "Form" : "List";
				frm.add_custom_button(label, () => frappe.set_route(view, doctype), section);
			}
		}
	},
});
