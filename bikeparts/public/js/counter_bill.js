frappe.ui.form.on("Sales Invoice", {
	refresh(frm) {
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
