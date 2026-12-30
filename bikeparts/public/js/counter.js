(() => {
	const page = frappe.pages["point-of-sale"];
	$(document).on("shown.bs.modal", (event) => {
		const dialog = window.cur_dialog;
		if (frappe.get_route()[0] !== "point-of-sale" || dialog?.$wrapper[0] !== event.target) return;
		const fields = dialog.fields_dict;
		if (!fields.company || !fields.pos_profile || !fields.balance_details) return;
		dialog.modal_body.addClass("shop-opening");
		if (!dialog.modal_body.children(".shop-opening-guide").length) {
			$("<p>", { class: "shop-opening-guide" })
				.text(__("Choose your checkout setup to see payment methods, then enter the money in your drawer."))
				.prependTo(dialog.modal_body);
		}
		dialog.get_primary_btn().addClass("shop-open-action");
	});
	const load = page.on_page_load;
	page.on_page_load = function (wrapper) {
		frappe.require(["point-of-sale.bundle.js", "/assets/bikeparts/css/counter.css"], () => {
			const Base = erpnext.PointOfSale.Controller;
			erpnext.PointOfSale.Controller = class extends Base {
				make_app() {
					$(wrapper).toggleClass("shop-checkout", this.pos_profile === "Bike Parts Counter");
					$(wrapper).toggleClass("shop-desktop-sell", this.pos_profile === "Bike Parts Counter"
						|| Boolean(frappe.boot.bikeparts_tiles?.some(tile => tile.id === "sell")));
					super.make_app();
					if (this.pos_profile === "Bike Parts Counter") {
						$(wrapper).find(".checkout-btn").attr({ role: "button", tabindex: 0 });
					}
				}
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
		$(wrapper).on("keydown", ".checkout-btn[role=button]", function (event) {
			if (event.key === "Enter" || event.key === " ") {
				event.preventDefault();
				if (!event.repeat) $(this).trigger("click");
			}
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
