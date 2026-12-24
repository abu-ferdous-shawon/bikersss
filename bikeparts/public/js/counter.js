(() => {
	const page = frappe.pages["point-of-sale"];
	const load = page.on_page_load;
	page.on_page_load = function (wrapper) {
		frappe.require("point-of-sale.bundle.js", () => {
			const Base = erpnext.PointOfSale.Controller;
			erpnext.PointOfSale.Controller = class extends Base {
				async make_new_invoice() {
					await super.make_new_invoice();
					if (this.pos_profile === "Bike Parts Counter" && !frappe.ui.open_dialogs.length) {
						this.item_selector.search_field.set_focus();
					}
				}
				prepare_menu() {
					super.prepare_menu();
					if (this.pos_profile === "Bike Parts Counter") {
						this.page.add_menu_item(__("Choose Sale Prices"), () => choosePrices(this));
					}
				}
			};
			load.call(this, wrapper);
		});
		$(wrapper).on("click", ".item-wrapper", () => {
			const pos = wrapper.pos;
			if (pos?.pos_profile === "Bike Parts Counter" && !frappe.ui.open_dialogs.length) {
				pos.item_selector.search_field.set_focus();
			}
		});
	};
	function choosePrices(pos) {
		if (!pos.frm || pos.frm.doc.docstatus !== 0) return;
		frappe.prompt({
			fieldname: "tier", fieldtype: "Select", label: __("Sale Prices"),
			options: [__("Retail"), __("Wholesale")], reqd: 1,
			default: pos.frm.doc.selling_price_list === "Bike Parts Wholesale" ? __("Wholesale") : __("Retail"),
		}, async ({tier}) => {
			await pos.frm.set_value("selling_price_list", tier === __("Wholesale") ? "Bike Parts Wholesale" : "Bike Parts Retail");
			await pos.item_selector.load_items_data();
			pos.item_selector.search_field.set_focus();
		}, __("Choose Sale Prices"));
	}
})();
