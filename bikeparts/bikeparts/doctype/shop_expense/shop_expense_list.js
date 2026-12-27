frappe.listview_settings["Shop Expense"] = {
	onload(list) {
		if (frappe.model.can_get_report("Shop Expense")) {
			list.page.add_inner_button(__("Shop Expense Totals"), () =>
				frappe.set_route("query-report", "Shop Expense Totals"));
		}
	},
};
