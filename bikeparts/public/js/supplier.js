frappe.ui.form.on("Supplier", {
	async refresh(frm) {
		const anchor = frm.get_field("supplier_name")?.$wrapper;
		anchor?.next(".bikeparts-supplier-actions").remove();
		if (!anchor || frm.is_new() || !frappe.boot.bikeparts_tiles?.some((t) => t.id === "suppliers")) return;

		const supplier = frm.doc.name;
		const actions = $("<div>", { class: "bikeparts-supplier-actions mb-3" }).insertAfter(anchor);
		const activity = await frappe.xcall(
			"bikeparts.suppliers.get_supplier_activity", { supplier_name: supplier }, "GET"
		);
		const add = (label, click) => frappe.ui
			.button({ label, variant: "outline", css_class: "mr-2 mb-2" }).appendTo(actions).on("click", click);
		const list = (doctype, filters) => {
			frappe.route_options = { ...(activity.company && { company: activity.company }), ...filters };
			frappe.set_route("List", doctype);
		};
		if (activity.contact_name && activity.contact_name !== frm.doc.supplier_name) {
			$("<p>").text(__("Contact person: {0}", [activity.contact_name])).appendTo(actions);
		}
		if (activity.bill_dues != null) {
			$("<p>").text(__("Unpaid bills: {0}", [format_currency(activity.bill_dues, "BDT")])).appendTo(actions);
		}
		const history = (title, filters) => bikeparts.showInvoiceHistory(title, "Purchase Invoice", { ...filters, company: activity.company });
		if (frappe.model.can_read("Purchase Invoice")) {
			const bills = { supplier, docstatus: 1, is_return: 0 };
			add(__("Purchases"), () => history(__("Purchases"), bills));
			add(__("Purchase Returns"), () => history(__("Purchase Returns"), { ...bills, is_return: 1 }));
			add(__("Unpaid Bills"), () => history(__("Unpaid Bills"), { ...bills, outstanding_amount: [">", 0] }));
		}
		if (frappe.model.can_read("Payment Entry")) {
			add(__("Payment History"), () => list("Payment Entry", { party_type: "Supplier", party: supplier, docstatus: 1 }));
		}
		if (activity.company && frappe.boot.allowed_reports?.["General Ledger"]) {
			add(__("Supplier Statement"), () => frappe.set_route("query-report", "General Ledger", {
				company: activity.company, party_type: "Supplier", party: [supplier],
			}));
		}
	},
});