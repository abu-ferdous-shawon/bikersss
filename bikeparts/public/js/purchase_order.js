frappe.ui.form.on("Purchase Order", {
	async onload(frm) {
		if (!frm.is_new() || frm.doc.items?.some(row => row.item_code)) return;
		const values = await frappe.xcall("bikeparts.purchases.order_defaults", {}, "GET");
		if (frm.doc.company && frm.doc.company !== values.company) return;
		await frm.set_value(values);
	},
});
