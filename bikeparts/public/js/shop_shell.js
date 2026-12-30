window.addEventListener(
	"keydown",
	(event) => {
		if (!frappe.boot?.bikeparts_hide_search) return;
		if ((event.ctrlKey || event.metaKey) && ["k", "g"].includes(event.key.toLowerCase())) {
			event.preventDefault();
			event.stopImmediatePropagation();
		}
	},
	true
);
frappe.provide("bikeparts");
$(document).on("page-change", () => {
	const [view, doctype] = frappe.get_route();
	const shopRecord = frappe.boot?.bikeparts_record_types?.includes(doctype);
	const tiles = frappe.boot?.bikeparts_tiles;
	const shopScreen = Array.isArray(tiles) && (
		["bike-shop", "bike-shop-stock"].includes(view)
		|| (view === "point-of-sale" && tiles.some(tile => tile.id === "sell"))
		|| (shopRecord && ["List", "Form", "Tree"].includes(view))
		|| (view === "query-report" && tiles.some(tile => tile.reports?.includes(doctype)
			|| (tile.id === "money" && doctype === "General Ledger")))
	);
	document.body.classList.toggle("bikeparts-button-screen", shopScreen);
	document.body.classList.toggle("bikeparts-record-list", Boolean(shopRecord && view === "List"));
	document.body.classList.toggle("bikeparts-record-form", Boolean(shopRecord && view === "Form"));
});
bikeparts.showInvoiceHistory = async (title, doctype, filters) => {
	const dialog = new frappe.ui.Dialog({ title, fields: [{ fieldname: "history", fieldtype: "HTML" }] });
	const body = dialog.fields_dict.history.$wrapper;
	const bills = $("<ul>", { class: "bikeparts-bill-history" }).appendTo(body);
	let offset = 0;
	const more = async () => {
		dialog.disable_primary_action();
		try {
			const rows = await frappe.xcall("frappe.client.get_list", {
				doctype, filters, fields: ["name", "posting_date", "currency", "grand_total", "outstanding_amount"],
				order_by: "posting_date desc, name desc", limit_start: offset, limit_page_length: 21,
			});
			if (!rows.length && !offset) $("<p>").text(__("No transactions")).appendTo(body);
			for (const row of rows.slice(0, 20)) {
				const amount = filters.outstanding_amount ? row.outstanding_amount : row.grand_total;
				const line = $("<li>").appendTo(bills);
				const open = $("<button>", { type: "button", class: "bikeparts-history-record" })
					.appendTo(line).on("click", () => {
						dialog.hide();
						frappe.set_route("Form", doctype, row.name);
					});
				$("<strong>").text(row.name).appendTo(open);
				$("<time>", { datetime: row.posting_date }).text(frappe.datetime.str_to_user(row.posting_date)).appendTo(open);
				$("<span>").text(format_currency(amount, row.currency)).appendTo(open);
				if (filters.outstanding_amount && frappe.model.can_create("Payment Entry")) {
					const label = doctype === "Sales Invoice" ? __("Receive Payment") : __("Pay Supplier");
					frappe.ui.button({ label, variant: "outline", css_class: "ml-2" })
						.appendTo(line).on("click", async () => {
							const draft = await frappe.xcall(
								"erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry",
								{ dt: doctype, dn: row.name }
							);
							const [payment] = frappe.model.sync(draft);
							dialog.hide();
							frappe.set_route("Form", payment.doctype, payment.name);
						});
				}
			}
			offset += 20;
			if (rows.length <= 20) dialog.get_primary_btn().hide();
		} finally {
			dialog.enable_primary_action();
		}
	};
	dialog.set_primary_action(__("Show more"), more);
	dialog.show();
	await more();
};
