frappe.pages["bike-shop"].on_page_load = (wrapper) => {
	wrapper.shop = frappe.ui.make_app_page({ parent: wrapper, title: __("Bike Shop"), single_column: true });

};

frappe.pages["bike-shop"].on_page_show = (wrapper) => {
	const page = wrapper.shop;
	const money = frappe.get_route()[1] === "money" && frappe.boot.bikeparts_tiles?.find(t => t.id === "money");
	page.main.empty();
	$(wrapper).removeClass("shop-ui shop-home shop-dashboard");
	page.set_title(money ? __("Money", null, "Bike Shop") : __("Bike Shop"));
	const grid = $("<div>", { class: "bike-shop-grid" }).appendTo(page.main);
	const section = (parent, heading) => {
		const block = $("<section>", { class: "shop-section" }).appendTo(parent);
		$("<h2>").text(heading).appendTo(block);
		return block;
	};
	const tile = (label, icon, click, parent = grid) => {
		const button = $("<button>", { class: "bike-shop-tile", type: "button" }).appendTo(parent);
		$("<span>", { "aria-hidden": "true" }).html(frappe.utils.icon(icon, "lg")).appendTo(button);
		$("<span>").text(label).appendTo(button);
		return button.on("click", click);
	};

	const dashboardView = "shop-overview";
	if ([dashboardView, "dashboard"].includes(frappe.get_route()[1]) && frappe.boot.bikeparts_tiles?.some(t => t.id === "dashboard")) {
		page.set_title(__("Dashboard"));
		$(wrapper).addClass("shop-ui shop-dashboard");
		grid.attr("class", "shop-dashboard-controls");
		tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop")).attr("class", "shop-ui-control");
		const field = $("<label>").text(__("Period")).appendTo(grid);
		const select = $("<select>", { class: "form-control" }).appendTo(field);
		for (const period of ["Today", "Month", "Year"]) {
			$("<option>").val(period).text(__(period)).appendTo(select);
		}
		const results = $("<div>", { class: "shop-dashboard-results" }).appendTo(page.main);
		let request = 0;
		select.on("change", async () => {
			const current = ++request;
			results.empty();
			bikeparts.shopState(results, __("Loading dashboard…"));
			let data;
			try {
				data = await frappe.xcall("bikeparts.dashboard.invoice_totals", { period: select.val() });
			} catch {
				if (current === request) bikeparts.shopState(results.empty(), __("Could not load the dashboard."), () => select.trigger("change"));
				return;
			}
			if (current !== request) return;
			results.empty();
			const metricGroups = new Map();
			const periodAmounts = [];
			const amountCard = (label, amount, heading = __("Period totals")) => {
				if (heading === __("Period totals")) periodAmounts.push({ label, value: Number(amount) });
				if (!metricGroups.has(heading)) {
					metricGroups.set(heading, $("<div>", { class: "shop-dashboard-metrics" }).appendTo(section(results, heading)));
				}
				return bikeparts.shopMetric(label, format_currency(amount, "BDT")).appendTo(metricGroups.get(heading));
			};
			for (const row of data.rows) {
				const label = row.doctype === "Sales Invoice" ? __("Net sales") : __("Net purchases");
				amountCard(label, row.amount)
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
				const heading = metric === data.expenses || metric === data.gross_profit ? __("Period totals") : __("Closing balances");
				amountCard(label, metric.amount, heading)
					.on("click", () => frappe.set_route("query-report", report, metric.filters));
			}
			if (periodAmounts.length) {
				const chart = $("<figure>", { class: "shop-period-chart" }).appendTo(results);
				$("<figcaption>").text(__("Period comparison")).appendTo(chart);
				const amounts = periodAmounts.map(row => row.value);
				const minimum = Math.min(0, ...amounts);
				const range = Math.max(0, ...amounts) - minimum || 1;
				const zero = -minimum / range * 100;
				for (const { label, value } of periodAmounts) {
					const row = $("<div>", { class: "shop-chart-row" }).appendTo(chart);
					$("<span>").text(label).appendTo(row);
					const track = $("<div>", { class: "shop-chart-track", "aria-hidden": "true" }).appendTo(row);
					$("<i>", { class: "shop-chart-zero" }).css("left", zero + "%").appendTo(track);
					$("<span>", { class: value < 0 ? "shop-chart-negative" : "" }).css({
						left: (Math.min(0, value) - minimum) / range * 100 + "%",
						width: Math.abs(value) / range * 100 + "%",
					}).appendTo(track);
					$("<strong>").text(format_currency(value, "BDT")).appendTo(row);
				}
			}
			const alerts = data.stock_alerts;
			if (alerts) {
				const stock = section(results, __("Stock alerts"));
				$("<p>").text(__("Stock at {0} · {1}", [alerts.warehouse,
					frappe.datetime.str_to_user(alerts.as_of)])).appendTo(stock);
				const counts = $("<div>", { class: "shop-dashboard-metrics" }).appendTo(stock);
				for (const [label, rows] of [[__("Low Stock"), alerts.low], [__("Out of stock"), alerts.out]]) {
					bikeparts.shopMetric(label, rows.length).appendTo(counts)
						.on("click", () => bikeparts.showStockAlerts(label, rows));
				}
			}
			const recent = section(results, __("Recent transactions"));
			if (!data.recent.length) $("<p>").text(__("No transactions in this period.")).appendTo(recent);
			const list = $("<ul>", { class: "shop-activity" }).appendTo(recent);
			for (const row of data.recent) {
				const item = $("<li>").appendTo(list);
				const link = $("<button>", { type: "button" }).appendTo(item)
					.on("click", () => frappe.set_route("Form", row.doctype, row.name));
				$("<strong>").text(row.name).appendTo(link);
				$("<span>").text(__(row.doctype)).appendTo(link);
				$("<time>", { datetime: row.posting_date }).text(frappe.datetime.str_to_user(row.posting_date)).appendTo(link);
			}
		}).trigger("change");
		return;
	}

	const returnTile = frappe.boot.bikeparts_tiles?.find(t => t.id === "return");
	if (frappe.get_route()[1] === "return" && returnTile) {
		page.set_title(__("Return", null, "Bike Shop"));
		grid.attr("class", "shop-toolbar");
		tile(__("Home"), "arrow-left", () => frappe.set_route("bike-shop"));
		const block = section(page.main, __("Find the original bill"));
		block.addClass("shop-return-search");
		const filters = { docstatus: 1, is_return: 0, pos_profile: "Bike Parts Counter", is_pos: 1, update_stock: 1 };
		const bill = frappe.ui.form.make_control({
			parent: block, render_input: true,
			df: { fieldtype: "Link", fieldname: "original_bill", label: __("Original bill"),
				options: "Sales Invoice", only_select: true, get_query: () => ({ filters }) },
		});
		const buttons = $("<div>", { class: "bike-shop-grid" }).appendTo(block);
		const open = tile(__("Open bill"), "file-text", () => {
			const name = bill.get_value();
			if (name) frappe.set_route("Form", "Sales Invoice", name);
		}, buttons).addClass("shop-sell").prop("disabled", true);
		bill.df.onchange = () => open.prop("disabled", !bill.get_value());
		tile(__("Browse bills"), "list", () => {
			frappe.route_options = { ...filters };
			frappe.set_route(returnTile.route);
		}, buttons);
		if (window.matchMedia("(min-width: 1024px)").matches) {
			const recent = section(page.main, __("Recent bills")).addClass("shop-ui shop-return-recent");
			const body = $("<div>").appendTo(recent);
			const loadBills = async () => {
				bikeparts.shopState(body.empty(), __("Loading recent bills…"));
				let bills;
				try {
					bills = await frappe.xcall("frappe.client.get_list", {
						doctype: "Sales Invoice", filters,
						fields: ["name", "customer_name", "posting_date", "grand_total", "currency"],
						order_by: "posting_date desc, posting_time desc, creation desc", limit_page_length: 10,
					});
				} catch {
					bikeparts.shopState(body.empty(), __("Could not load recent bills."), loadBills);
					return;
				}
				body.empty();
				if (!bills.length) bikeparts.shopState(body, __("No recent counter bills found."));
				for (const row of bills) {
					const link = $("<button>", { type: "button", class: "shop-ui-card shop-return-bill" })
						.appendTo(body).on("click", () => frappe.set_route("Form", "Sales Invoice", row.name));
					$("<strong>").text(row.name).appendTo(link);
					$("<span>").text(row.customer_name).appendTo(link);
					$("<time>", { datetime: row.posting_date }).text(frappe.datetime.str_to_user(row.posting_date)).appendTo(link);
					$("<strong>").text(format_currency(row.grand_total, row.currency)).appendTo(link);
				}
			};
			loadBills();
		}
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
	const descriptions = {
		sell: __("Scan parts and make a bill."),
		return: __("Find a bill to return parts."),
		products: __("Find a part by name or code."),
		stock: __("Check stock and record counts."),
		buy: __("Order and receive parts."),
		customers: __("Find customer details and bills."),
		suppliers: __("Find supplier details and bills."),
		dashboard: __("See the shop totals."),
		money: __("Open cash and bank books."),
		expenses: __("Review shop spending."),
		reports: __("Open shop reports."),
		settings: __("Manage shop setup."),
	};
	const tiles = frappe.boot.bikeparts_tiles || [];
	$(wrapper).addClass("shop-ui shop-home");
	grid.attr("class", "shop-home-layout");
	if (!tiles.length) {
		$("<p>", { class: "shop-ui-state" }).text(__("Ask your administrator to give you access to the shop.")).appendTo(grid);
	}
	for (const [group, heading, ids] of [
		["counter", __("Counter"), ["sell", "return"]],
		["goods", __("Goods"), ["products", "stock", "buy"]],
		["people", __("People"), ["customers", "suppliers"]],
		["management", __("Shop management"), ["dashboard", "money", "expenses", "reports", "settings"]],
	]) {
		const allowed = ids.map(id => tiles.find(t => t.id === id)).filter(Boolean);
		if (!allowed.length) continue;
		const block = $("<section>", { class: "shop-home-" + group }).appendTo(grid);
		$("<h2>").text(heading).appendTo(block);
		const buttons = $("<div>", { class: "shop-home-cards" }).appendTo(block);
		for (const { id, route } of allowed) {
			const [label, icon] = actions[id];
			// Desk reads bike-shop/dashboard as the Dashboard record list inside the Bike Shop shell.
			const destination = id === "dashboard" ? ["bike-shop", dashboardView]
				: id === "return" ? ["bike-shop", "return"] : route;
			const card = bikeparts.shopCard({ label, icon, description: descriptions[id],
				open: () => frappe.set_route(destination),
			}).appendTo(buttons);
			if (id === "sell") card.addClass("shop-ui-featured");
		}
	}
};
