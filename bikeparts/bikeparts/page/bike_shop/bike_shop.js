frappe.pages["bike-shop"].on_page_load = (wrapper) => {
	wrapper.shop = frappe.ui.make_app_page({ parent: wrapper, title: __("Bike Shop"), single_column: true });
	if (frappe.boot.bikeparts_settings) {
		wrapper.shop.add_menu_item(__("Download Backups"), () => frappe.set_route("backups"));
	}
};

frappe.pages["bike-shop"].on_page_show = (wrapper) => {
	const page = wrapper.shop;
	const stock = frappe.get_route()[1] === "stock";
	page.main.empty();
	page.set_title(stock ? __("Stock", null, "Bike Shop") : __("Bike Shop"));
	const grid = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
	const tile = (label, icon, click) => {
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(grid);
		$("<span>", { "aria-hidden": "true" }).html(frappe.utils.icon(icon, "lg")).appendTo(button);
		$("<span>").text(label).appendTo(button);
		button.on("click", click);
	};

	if (stock) {
		tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
		tile(__("Low Stock"), "layers", bikeparts.lowStock);
		for (const [doctype, label, action, icon] of [
			["Stock Reconciliation", __("Count Stock"), "count", "package"],
			["Stock Entry", __("Damaged Stock"), "damage", "package"],
			["Stock Entry", __("Lost Stock"), "loss", "package"],
		]) {
			if (frappe.model.can_create(doctype)) tile(label, icon, () => bikeparts.stockDraft(label, action));
		}
		return;
	}

	const actions = {
		sell: [__("Sell", null, "Bike Shop"), "shopping-cart"],
		return: [__("Return", null, "Bike Shop"), "arrow-left"],
		buy: [__("Buy", null, "Bike Shop"), "package"],
		products: [__("Products", null, "Bike Shop"), "package"],
		stock: [__("Stock", null, "Bike Shop"), "layers"],
		customers: [__("Customers", null, "Bike Shop"), "users"],
		suppliers: [__("Suppliers", null, "Bike Shop"), "truck"],
		money: [__("Money", null, "Bike Shop"), "wallet"],
		reports: [__("Reports", null, "Bike Shop"), "chart-column"],
		settings: [__("Settings", null, "Bike Shop"), "settings"],
	};
	const tiles = frappe.boot.bikeparts_tiles || [];
	if (!tiles.length) grid.text(__("Ask your administrator to give you access to the shop."));
	for (const { id, route } of tiles) {
		tile(...actions[id], () => {
			if (id === "return") frappe.route_options = { docstatus: 1, is_return: 0 };
			frappe.set_route(route);
		});
	}
};