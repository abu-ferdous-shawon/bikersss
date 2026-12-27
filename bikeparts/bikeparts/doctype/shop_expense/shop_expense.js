frappe.ui.form.on("Shop Expense", {
	async setup(frm) {
		const group = await frappe.xcall("bikeparts.bikeparts.doctype.shop_expense.shop_expense.category_group");
		frm.set_query("category", () => ({ filters: { parent_account: group, is_group: 0, disabled: 0 } }));
		frm.set_query("mode_of_payment", () => ({ filters: { enabled: 1, type: ["in", ["Cash", "Bank"]] } }));
	},
});
