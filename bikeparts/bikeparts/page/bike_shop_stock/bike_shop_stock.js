frappe.pages["bike-shop-stock"].on_page_load = (wrapper) => {
	const page = frappe.ui.make_app_page({ parent: wrapper, title: __("Stock", null, "Bike Shop"), single_column: true });
	const section = (label) => {
		const block = $("<section>", { class: "shop-section" }).appendTo(page.main);
		$("<h2>").text(label).appendTo(block);
		return $("<div>", { class: "bike-shop-grid" }).appendTo(block);
	};
	const tile = (grid, label, icon, click) => {
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(grid);
		$("<span>", { "aria-hidden": "true" }).html(frappe.utils.icon(icon, "lg")).appendTo(button);
		$("<span>").text(label).appendTo(button);
		button.on("click", click);
	};

	const toolbar = $("<div>", { class: "shop-toolbar" }).appendTo(page.main);
	tile(toolbar, __("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
	const alerts = section(__("Stock alerts"));
	for (const [label, out] of [[__("Out of stock"), true], [__("Low Stock"), false]]) {
		tile(alerts, label, "layers", async () => {
			const rows = await frappe.xcall("bikeparts.inventory.get_stock_alerts", {}, "GET");
			bikeparts.showStockAlerts(label, rows.filter(row => (row.quantity <= 0) === out));
		});
	}
	const adjustments = [
		["Stock Reconciliation", __("Count Stock"), "count", "package"],
		["Stock Entry", __("Damaged Stock"), "damage", "package"],
		["Stock Entry", __("Lost Stock"), "loss", "package"],
	].filter(([doctype]) => frappe.model.can_create(doctype));
	if (adjustments.length) {
		const grid = section(__("Stock adjustments"));
		for (const [, label, action, icon] of adjustments) {
			tile(grid, label, icon, () => bikeparts.stockDraft(label, action));
		}
	}
};
