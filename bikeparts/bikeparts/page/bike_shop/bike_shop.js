frappe.pages["bike-shop"].on_page_load = (wrapper) => {
	wrapper.shop = frappe.ui.make_app_page({ parent: wrapper, title: __("Bike Shop"), single_column: true });

};

frappe.pages["bike-shop"].on_page_show = (wrapper) => {
	const page = wrapper.shop;
	const money = frappe.get_route()[1] === "money" && frappe.boot.bikeparts_tiles?.find(t => t.id === "money");
	page.main.empty();
	page.set_title(money ? __("Money", null, "Bike Shop") : __("Bike Shop"));
	const grid = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
	const tile = (label, icon, click) => {
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(grid);
		$("<span>", { "aria-hidden": "true" }).html(frappe.utils.icon(icon, "lg")).appendTo(button);
		$("<span>").text(label).appendTo(button);
		button.on("click", click);
	};

	if (frappe.get_route()[1] === "dashboard" && frappe.boot.bikeparts_tiles?.some(t => t.id === "dashboard")) {
		page.set_title(__("Dashboard"));
		tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
		const select = $("<select>", { class: "form-control", "aria-label": __("Period") }).appendTo(grid);
		for (const period of ["Today", "Month", "Year"]) {
			$("<option>").val(period).text(__(period)).appendTo(select);
		}
		const results = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
		let request = 0;
		select.on("change", async () => {
			const current = ++request;
			results.empty();
			const data = await frappe.xcall("bikeparts.dashboard.invoice_totals", { period: select.val() });
			if (current !== request) return;
			for (const row of data.rows) {
				const label = row.doctype === "Sales Invoice" ? __("Net sales") : __("Net purchases");
				$("<button>", { type: "button", class: "bike-shop-tile" })
					.text(label + " · " + format_currency(row.amount, "BDT")).appendTo(results)
					.on("click", () => {
						frappe.route_options = data.filters;
						frappe.set_route("List", row.doctype);
					});
			}
			for (const [metric, report, label] of [
				[data.expenses, "Shop Expense Totals", __("Expenses")],
				[data.gross_profit, "Gross Profit", __("Gross Profit")],
				[data.stock_value, "Stock Balance", __("Closing stock value")],
				[data.receivables, "Accounts Receivable", __("Customer receivables")],
				[data.payables, "Accounts Payable", __("Supplier payables")],
				[data.cash, "General Ledger", __("Cash balance")],
				[data.bank, "General Ledger", __("Bank balance")],
			]) {
				if (!metric) continue;
				$("<button>", { type: "button", class: "bike-shop-tile" })
					.text(label + " · " + format_currency(metric.amount, "BDT")).appendTo(results)
					.on("click", () => frappe.set_route("query-report", report, metric.filters));
			}
			const alerts = data.stock_alerts;
			if (alerts) {
				$("<p>").text(__("Stock at {0} · {1}", [alerts.warehouse,
					frappe.datetime.str_to_user(alerts.as_of)])).appendTo(results);
				for (const [label, rows] of [[__("Low Stock"), alerts.low], [__("Out of stock"), alerts.out]]) {
					$("<button>", { type: "button", class: "bike-shop-tile" })
						.text(label + " · " + rows.length).appendTo(results)
						.on("click", () => bikeparts.showStockAlerts(label, rows));
				}
			}
			const recent = $("<section>").appendTo(results);
			$("<h3>").text(__("Recent transactions")).appendTo(recent);
			if (!data.recent.length) $("<p>").text(__("No transactions in this period.")).appendTo(recent);
			for (const row of data.recent) {
				$("<button>", { type: "button", class: "btn btn-default btn-block" }).appendTo(recent)
					.text([frappe.datetime.str_to_user(row.posting_date), __(row.doctype), row.name].join(" · "))
					.on("click", () => frappe.set_route("Form", row.doctype, row.name));
			}
		}).trigger("change");
		return;
	}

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

	const reports = frappe.boot.bikeparts_tiles?.find(t => t.id === "reports");
	if (reports && frappe.get_route()[1] === "reports") {
		page.set_title(__("Reports", null, "Bike Shop"));
		tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
		for (const name of reports.reports) {
			const filters = name.startsWith("Shop ") ? {} : { company: reports.company };
			if (name === "POS Register") filters.group_by = "Cashier";
			if (["Item-wise Sales Register", "Item-wise Purchase Register"].includes(name)) filters.group_by = "Item";
			if (name === "Gross Profit") {
				filters.group_by = "Item Code";
				filters.include_returned_invoices = 1;
			}
			tile(__(name), "chart-column", () => frappe.set_route("query-report", name, filters));
		}
		return;
	}

	const actions = {
		dashboard: [__("Dashboard"), "chart-column"],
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
