frappe.pages["bike-shop"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Bike Shop"),
		single_column: true,
	});
	const actions = {
		sell: { label: __("Sell", null, "Bike Shop"), icon: "shopping-cart" },
		return: { label: __("Return", null, "Bike Shop"), icon: "arrow-left" },
		buy: { label: __("Buy", null, "Bike Shop"), icon: "package" },
		stock: { label: __("Stock", null, "Bike Shop"), icon: "layers" },
		customers: { label: __("Customers", null, "Bike Shop"), icon: "users" },
		vendors: { label: __("Vendors", null, "Bike Shop"), icon: "truck" },
		money: { label: __("Money", null, "Bike Shop"), icon: "wallet" },
		reports: { label: __("Reports", null, "Bike Shop"), icon: "chart-column" },
	};

	const tiles = frappe.boot.bikeparts_tiles || [];
	if (!tiles.length) {
		$("<p>")
			.text(__("Ask your administrator to give you access to the shop."))
			.appendTo(page.main);
		return;
	}

	const grid = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
	for (const { id, route } of tiles) {
		const action = actions[id];
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(grid);
		$("<span>", { "aria-hidden": "true" })
			.html(frappe.utils.icon(action.icon, "lg"))
			.appendTo(button);
		$("<span>").text(action.label).appendTo(button);
		button.on("click", () => {
			if (id === "return") frappe.route_options = { docstatus: 1, is_return: 0 };
			frappe.set_route(route);
		});
	}

	if (frappe.boot.bikeparts_settings) {
		frappe.ui
			.button({ label: __("Shop Settings"), icon: "settings", variant: "outline" })
			.appendTo(page.main)
			.on("click", () => frappe.set_route("Form", "Shop Settings"));
		page.add_menu_item(__("Download Backups"), () => frappe.set_route("backups"));
	}
};
