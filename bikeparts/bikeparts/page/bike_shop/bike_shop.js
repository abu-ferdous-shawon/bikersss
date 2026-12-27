frappe.pages["bike-shop"].on_page_load = (wrapper) => {
	wrapper.shop = frappe.ui.make_app_page({ parent: wrapper, title: __("Bike Shop"), single_column: true });

};

frappe.pages["bike-shop"].on_page_show = (wrapper) => {
	const page = wrapper.shop;
	const stock = frappe.get_route()[1] === "stock" && frappe.boot.bikeparts_tiles?.some(t => t.id === "stock");
	const money = frappe.get_route()[1] === "money" && frappe.boot.bikeparts_tiles?.find(t => t.id === "money");
	page.main.empty();
	page.set_title(money ? __("Money", null, "Bike Shop") : stock ? __("Stock", null, "Bike Shop") : __("Bike Shop"));
	const grid = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
	const tile = (label, icon, click) => {
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(grid);
		$("<span>", { "aria-hidden": "true" }).html(frappe.utils.icon(icon, "lg")).appendTo(button);
		$("<span>").text(label).appendTo(button);
		button.on("click", click);
	};

	if (money) {
		tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
		for (const account of money.accounts) {
			const label = account.account_type === "Cash" ? __("Cashbook · {0}", [account.account_name])
				: __("Bankbook · {0}", [account.account_name]);
			tile(label, "wallet", () => frappe.set_route("query-report", "General Ledger", {
				company: money.company, account: [account.name],
				from_date: frappe.datetime.add_months(frappe.datetime.get_today(), -1),
				to_date: frappe.datetime.get_today(),
			}));
		}
		if (!money.accounts.length) $("<p>").text(__("No cash or bank accounts found.")).appendTo(grid);
		return;
	}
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
		expenses: [__("Expenses"), "file-text"],
		reports: [__("Reports", null, "Bike Shop"), "chart-column"],
		settings: [__("Settings", null, "Bike Shop"), "settings"],
	};
	const tiles = frappe.boot.bikeparts_tiles || [];
	if (!tiles.length) grid.text(__("Ask your administrator to give you access to the shop."));
	for (const { id, route } of tiles) {
		tile(...actions[id], () => {
			if (id === "return") frappe.route_options = { docstatus: 1, is_return: 0, pos_profile: "Bike Parts Counter" };
			frappe.set_route(route);
		});
	}
};
