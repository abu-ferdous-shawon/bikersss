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
		const sections = {
			[__("Business")]: [
				"Company",
				"Address",
				"Letter Head",
				"Print Format",
				"Document Naming Settings",
			],
			[__("Payments and tax")]: [
				"POS Profile",
				"POS Settings",
				"Mode of Payment",
				"Bank Account",
				"Sales Taxes and Charges Template",
				"Purchase Taxes and Charges Template",
			],
			[__("Products and expenses")]: ["UOM", "Item Group", "Brand", "Account"],
			[__("Users and security")]: [
				"User",
				"Role Profile",
				"User Permission",
				"System Settings",
			],
		};
		for (const [section, doctypes] of Object.entries(sections)) {
			for (const doctype of doctypes) {
				if (!frappe.model.can_read(doctype)) continue;
				const view = frappe.model.is_single(doctype) ? "Form" : "List";
				frm.add_custom_button(__(doctype), () => frappe.set_route(view, doctype), section);
			}
		}
	},
});
