frappe.pages["bike-shop-stock"].on_page_load = (wrapper) => {
	const page = frappe.ui.make_app_page({ parent: wrapper, title: __("Stock", null, "Bike Shop"), single_column: true });
	const grid = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
	const tile = (label, icon, click) => {
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(grid);
		$("<span>", { "aria-hidden": "true" }).html(frappe.utils.icon(icon, "lg")).appendTo(button);
		$("<span>").text(label).appendTo(button);
		button.on("click", click);
	};

	tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
	tile(__("Low Stock"), "layers", bikeparts.lowStock);
	for (const [doctype, label, action, icon] of [
		["Stock Reconciliation", __("Count Stock"), "count", "package"],
		["Stock Entry", __("Damaged Stock"), "damage", "package"],
		["Stock Entry", __("Lost Stock"), "loss", "package"],
	]) {
		if (frappe.model.can_create(doctype)) tile(label, icon, () => bikeparts.stockDraft(label, action));
	}
};
