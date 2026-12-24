frappe.ui.form.on("Customer", {
	async refresh(frm) {
		const anchor = frm.get_field("customer_name")?.$wrapper;
		anchor?.next(".bikeparts-customer-actions").remove();
		if (!anchor || frm.is_new() || !frappe.boot.bikeparts_tiles?.some(
			(tile) => tile.id === "customers" || tile.id === "money"
		)) return;

		const customer = frm.doc.name;
		const actions = $("<div>", { class: "bikeparts-customer-actions mb-3" }).insertAfter(anchor);
		const activity = await frappe.xcall(
			"bikeparts.customers.get_customer_activity", { customer_name: customer }, "GET"
		);
		const addAction = (label, click) => frappe.ui
			.button({ label, variant: "outline", css_class: "mr-2 mb-2" }).appendTo(actions).on("click", click);
		const companyFilter = activity.company ? { company: activity.company } : {};
		const list = (doctype, filters) => {
			frappe.route_options = { ...companyFilter, ...filters };
			frappe.set_route("List", doctype);
		};
		const history = (title, filters) => bikeparts.showInvoiceHistory(title, "Sales Invoice", { ...filters, company: activity.company });
		if (frappe.model.can_read("Sales Invoice")) {
			const saleFilters = { customer, docstatus: 1, is_return: 0 };
			if (activity.invoice_dues != null) {
				$("<p>", { class: "mb-2" }).text(
					__("Unpaid bills: {0}", [format_currency(activity.invoice_dues, "BDT")])
				).appendTo(actions);
			}
			addAction(__("Sales History"), () => history(__("Sales History"), saleFilters));
			addAction(__("Returns"), () => history(__("Returns"), { ...saleFilters, is_return: 1 }));
			addAction(__("Unpaid Bills"), () => history(__("Unpaid Bills"), {
				...saleFilters, outstanding_amount: [">", 0],
			}));
		}
		if (frappe.model.can_read("Payment Entry")) {
			addAction(__("Payment History"), () => list("Payment Entry", { party_type: "Customer", party: customer, docstatus: 1 }));
		}
		if (activity.company && frappe.boot.allowed_reports?.["General Ledger"]) {
			addAction(__("Customer Statement"), () => {
				frappe.set_route("query-report", "General Ledger", {
					company: activity.company, party_type: "Customer", party: [customer],
				});
			});
		}
	},
});
