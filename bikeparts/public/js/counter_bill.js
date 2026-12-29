frappe.ui.form.on("Sales Invoice", {
	refresh(frm) {
		if (frm.doc.docstatus === 1 && frm.doc.pos_profile === "Bike Parts Counter" && frm.has_perm("print")) {
			for (const [label, format] of [["Counter Receipt", "Shop Counter Receipt"], ["A4 Invoice", "Shop A4 Invoice"]]) {
				frm.add_custom_button(__(label), () =>
					frappe.utils.print("Sales Invoice", frm.doc.name, format, null, frappe.boot.lang), __("Print"));
			}
		}
		if (frm.doc.docstatus === 1 && frm.doc.is_pos && !frm.doc.is_return &&
			frm.doc.pos_profile === "Bike Parts Counter" && frappe.boot.bikeparts_tiles?.some(t => t.id === "return")) {
			frm.add_custom_button(__("Return Goods"), () => open_shop_return(frm.doc.name));
			frm.add_custom_button(__("Return History"), () => {
				frappe.route_options = {return_against: frm.doc.name, is_return: 1};
				frappe.set_route("List", "Sales Invoice");
			});
		}
		if (frm.doc.docstatus !== 1 || !frm.doc.is_pos || frm.doc.is_return ||
			frm.doc.pos_profile !== "Bike Parts Counter" ||
			!(frappe.session.user === "Administrator" || frappe.user.has_role("Shop Bill Canceller"))) return;
		frm.add_custom_button(__("Cancel Bill"), () => {
			frappe.prompt({fieldtype: "Small Text", fieldname: "reason", label: __("Cancellation Reason"), reqd: 1},
				({reason}) => frappe.confirm(__("Cancel this bill and reverse the sale?"), async () => {
					await frappe.call({method: "bikeparts.counter.cancel_bill", args: {name: frm.doc.name, reason}});
					await frm.reload_doc();
				}), __("Cancel Bill"));
		});
	},
});

async function open_shop_return(name) {
	const method = "bikeparts.returns.";
	const rows = await frappe.xcall(method + "options", {name});
	if (!rows.length) return frappe.msgprint(__("All goods have been returned."));
	const fields = rows.flatMap((row, i) => [
		{fieldtype: "Section Break", label: __("{0} · up to {1}", [
			frappe.utils.escape_html(row.product + " (" + row.code + ")"),
			frappe.utils.escape_html(row.available + " " + __(row.uom)),
		])},
		{fieldtype: "Float", fieldname: "qty_" + i, label: __("Quantity to return")},
		{fieldtype: "Check", fieldname: "damaged_" + i, label: __("Damaged Goods")},
	]);
	fields.push({fieldtype: "Section Break", label: __("Refund details")},
		{fieldtype: "Select", fieldname: "refund", label: __("Refund Method"),
		options: ["Cash", "Customer Credit"], reqd: 1},
		{fieldtype: "Select", fieldname: "reason", label: __("Return Reason"),
			options: ["", __("Wrong Part"), __("Damaged Goods"), __("Other")], reqd: 1},
		{fieldtype: "Small Text", fieldname: "detail", label: __("Reason Details"),
			depends_on: doc => doc.reason === __("Other"), mandatory_depends_on: doc => doc.reason === __("Other")});
	const dialog = new frappe.ui.Dialog({title: __("Return against {0}", [frappe.utils.escape_html(name)]), fields,
		primary_action_label: __("Review Refund"), async primary_action(values) {
			const lines = rows.map((row, i) => ({row: row.row, available: row.available,
				qty: values["qty_" + i], damaged: values["damaged_" + i]})).filter(row => row.qty);
			const args = {name, lines, refund: values.refund, reason: values.reason === __("Other") ? values.detail : values.reason};
			const amount = await frappe.xcall(method + "prepare", args);
			frappe.confirm(__("Submit this return for BDT {0}?", [amount]), async () => {
				const result = await frappe.xcall(method + "prepare", {...args, post: true});
				dialog.hide();
				frappe.set_route("Form", "Sales Invoice", result);
			});
		}});
	dialog.show();
}
