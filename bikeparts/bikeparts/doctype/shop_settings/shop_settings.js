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
		const sections = [
			[__("Shop details"), [
				["Company", __("Business Profile")],
				["Address", __("Shop Address")],
				["Letter Head", __("Shop Logo and Header")],
				["Print Format", __("Invoice and Receipt Layouts")],
				["Document Naming Settings", __("Document Numbers")],
			]],
			[__("Payments and tax"), [
				["POS Profile", __("Checkout Setup")],
				["POS Settings", __("Checkout Options")],
				["Mode of Payment", __("Payment Methods")],
				["Bank Account", __("Bank Accounts")],
				["Sales Taxes and Charges Template", __("Sales Tax Rates")],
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
