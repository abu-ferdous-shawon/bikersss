# Shop code map

Desk loads the versioned desktop theme through `bikeparts/hooks.py`. Its source is `bikeparts/public/css/bikeparts_shop.bundle.css`. The old `bikeparts/public/css/shop_ui.css` URL imports the theme for compatibility.

`bikeparts/public/js/customer_list.js` and `bikeparts/public/js/supplier_list.js` mark their shop list wrappers for the shared desktop split-button styling in `bikeparts/public/css/bikeparts_shop.bundle.css`.

`bikeparts/public/js/shop_shell.js` marks active shop routes for desktop button styling and clears the marker on leaving them. `bikeparts/public/css/bikeparts_shop.bundle.css` themes Desk solid primary buttons such as Add Customer and Save Customer through the Espresso button colour variables.

Desktop Sell layout is in `bikeparts/public/css/counter.css` under the 1024px media query. `bikeparts/public/js/counter.js` activates it for the Bike Parts Counter or staff with the Sell tile using another POS profile. It uses shared tokens from `bikeparts/public/css/bikeparts_shop.bundle.css`. ERPNext supplies the product photos, cart controls and checkout action.

The Dashboard shortcut in `bikeparts/bikeparts/page/bike_shop/bike_shop.js` uses the Bike Shop subview `shop-overview` to avoid a Desk shell and DocType name collision.

Dashboard layout and period refresh are in `bikeparts/bikeparts/page/bike_shop/bike_shop.js` and the adjacent `bike_shop.css`. Metric cards and retry states use `bikeparts/public/js/shop_ui.js` and `bikeparts/public/css/bikeparts_shop.bundle.css`. Dashboard labels are in `bikeparts/translations/bn.csv`.

Home uses `bikeparts/public/css/bikeparts_shop.bundle.css` for scoped colours, typography and cards. `bikeparts/hooks.py` loads the stylesheet and includes the shared card renderer, `bikeparts/public/js/shop_ui.js`, in the Bike Shop page script. The Home branch in `bikeparts/bikeparts/page/bike_shop/bike_shop.js` places server-approved tiles in task groups, with desktop and phone positioning in the adjacent `bike_shop.css`. Home labels and descriptions are in `bikeparts/translations/bn.csv`.

`bikeparts/fields.py` defines shop record columns and optional form fields to hide. The `simplify_shop_views` patch and install hook apply these settings. `bikeparts/navigation.py` supplies the shop record types to `shop_shell.js`, and `public/css/shop_records.css` styles record lists, forms and clickable bill histories.

`bikeparts/public/js/item_list.js` groups the Add Product fields and gates pricing by role. It shares `bikeparts/public/css/products.css` with `bikeparts/public/js/item.js` for catalog headers, keyboard focus and mobile product actions.

`bikeparts/bikeparts/page/bike_shop_stock/bike_shop_stock.js` groups stock alerts and permitted adjustment actions. Its stylesheet shares the Home styles. `bikeparts/public/js/stock_actions.js` displays product balances and collects count, damage and loss drafts, with instructions translated in `bikeparts/translations/bn.csv`.

`bikeparts/bikeparts/page/bike_shop/bike_shop.js` groups permitted Home shortcuts and renders Dashboard amount cards, stock alerts and dated transaction links. Its sibling `bike_shop.css` styles these screens for desktop, phone and keyboard use. `bikeparts/translations/bn.csv` contains the Bangla labels.

`bikeparts/patches/grant_balance_sheet.py` grants existing sites Accountant access to Balance Sheet, listed through `FINANCE_REPORTS` in `bikeparts/shop_roles.py`.

`bikeparts/dashboard.py` shares opening-invoice exclusions between trade totals and their drill-downs. `test_accounting.py` checks imported dues against both trade and party balances.

`bikeparts/returns.py` checks cumulative submitted credit notes under the original bill lock. `test_counter.py` covers mixed cash and customer-credit returns.

`bikeparts/counter.py` checks combined line and bill discounts against the limit in `shop_settings.json`. The Shop Settings controller validates the limit, `bn.csv` supplies Bangla labels, and `test_counter.py` covers the ceiling.

[README](../README.md) links to the [functionality reference](functionality.md) and [shop user manual](user_manual.md). The reference describes M1–M6 scope and permissions. The manual follows the operating screens and staff handoffs.

## M6 dashboard

`bikeparts/bikeparts/report/shop_stock_alerts/`, `shop_return_summary/` and `shop_transaction_audit/` provide searchable Desk reports. `bikeparts/reporting.py` shares column definitions, date validation and search. The Reports menu in `bikeparts/navigation.py` also exposes the existing expense totals report. `bikeparts/returns.py` records exceptional approval on the submitted credit note. `bikeparts/test_counter.py` exercises refund, audit, Excel and PDF results. `bikeparts/test_m1.py` exercises permitted report outputs and denied actions.

`bikeparts/dashboard.py` groups the existing warehouse alerts and lists the latest ten submitted, readable vouchers in the selected period. The Bike Shop page renders both and reuses the alert dialog in `bikeparts/public/js/stock_actions.js`. `bikeparts/test_inventory.py` and `bikeparts/test_counter.py` cover alert transitions and cancellation.

`bikeparts/shop_roles.py` defines the standard report catalog and grants. `bikeparts/patches/grant_standard_reports.py` installs them on existing sites. `bikeparts/navigation.py` supplies permitted reports to the Bike Shop page, with Bangla labels in `bikeparts/translations/bn.csv`. `bikeparts/test_m1.py` checks report visibility and execution by role.

`bikeparts/navigation.py` supplies the permitted cash and bank accounts to both Money and Dashboard. `bikeparts/dashboard.py` reads each account type's closing General Ledger balance. The Bike Shop page opens the matching ledger, with labels in `bikeparts/translations/bn.csv`. `bikeparts/test_accounting.py` checks both balances against a posted opening journal, and `bikeparts/test_m1.py` checks role access.

`bikeparts/dashboard.py` reads outstanding customer and supplier voucher amounts from Accounts Receivable and Accounts Payable. The Bike Shop page opens each filtered report, with Bangla tile labels in `bikeparts/translations/bn.csv`. `bikeparts/shop_roles.py` and `bikeparts/patches/grant_party_balance_reports.py` install report permissions. `bikeparts/test_accounting.py` checks balances through partial and full payment, and `bikeparts/test_m1.py` checks role access and report dates.

`bikeparts/dashboard.py` totals closing values from permitted Stock Balance rows. The Bike Shop page links to that report and `bikeparts/translations/bn.csv` labels the tile. `bikeparts/shop_roles.py` and `bikeparts/patches/grant_stock_balance.py` grant report access. `bikeparts/test_counter.py` compares the value change to a stock ledger movement and `bikeparts/test_m1.py` covers role access.

`bikeparts/dashboard.py` sums visible Gross Profit report lines. The Bike Shop page links to the filtered report and `bikeparts/translations/bn.csv` supplies its Bangla label. `bikeparts/shop_roles.py` and the registered `bikeparts/patches/grant_gross_profit.py` install report access. `bikeparts/test_counter.py` checks a costed sale and `bikeparts/test_m1.py` checks dashboard permissions.

`bikeparts/dashboard.py` includes the permitted Shop Expense Totals result, and `bikeparts/bikeparts/page/bike_shop/bike_shop.js` opens its category breakdown for the selected period. `bikeparts/test_expenses.py` checks the dashboard amount after approval and cancellation.

`bikeparts/dashboard.py` totals permitted submitted invoices for each period. `bikeparts/navigation.py` exposes the dashboard tile, and `bikeparts/bikeparts/page/bike_shop/bike_shop.js` renders totals and filtered bill links. `bikeparts/translations/bn.csv` supplies Bangla labels. `bikeparts/test_m1.py` checks role access and compares totals with invoice rows.

## M5 accounting

`bikeparts/bikeparts/doctype/shop_expense/` contains the short form, approval permissions, Journal Entry posting and cancellation, and expense list action. A separate request document keeps expense approval scoped to the validated two-line voucher. `bikeparts/bikeparts/report/shop_expense_totals/` totals approved expenses by category and date range.

`bikeparts/navigation.py` and `bikeparts/bikeparts/page/bike_shop/bike_shop.js` expose Expenses to the appropriate roles. `bikeparts/test_expenses.py` verifies permissions, postings, reversals and report totals. `bikeparts/test_purchases.py` compares the receipt stock value change to its inventory account debit.

`bikeparts/counter.py` reconciles the shop's POS Closing Entry with its opening float, session payments and documented drawer movements. `bikeparts/hooks.py`, `bikeparts/patches.txt` and `bikeparts/patches/install_drawer_closing.py` install the count, movement and variance fields and run server validation. `bikeparts/test_counter.py` exercises closing and `bikeparts/translations/bn.csv` contains the Bangla labels and messages. `docs/field_map.md` records the drawer inputs.

`bikeparts/navigation.py` supplies permitted cash and bank accounts to the Money tile. `bikeparts/bikeparts/page/bike_shop/bike_shop.js` opens the General Ledger with company, account and date filters. Labels are in `bikeparts/translations/bn.csv`. `bikeparts/test_accounting.py` verifies ledger results and `bikeparts/test_m1.py` covers role visibility.

`bikeparts/test_accounting.py` verifies company posting accounts, opening balances and Accountant settlement of customer and supplier bills.

`bikeparts/public/js/shop_shell.js` and `bikeparts/translations/bn.csv` expose invoice-linked payment drafts from unpaid bill history in English and Bangla.

`bikeparts/shop_roles.py`, `bikeparts/patches/grant_accountant_payments.py` and `bikeparts/patches.txt` grant Accountant payment submission on fresh and existing installations. `bikeparts/test_m1.py` checks the permission.

## M4c printing

| Files | Responsibility |
| --- | --- |
| `bikeparts/bikeparts/print_format/`, `bikeparts/templates/shop_bill.html` | Standard receipt, A4 invoice and barcode label formats, with shared sale and refund details. |
| `bikeparts/printing.py`, `pyproject.toml` | Encode each registered barcode as a printable Code 128 image. |
| `bikeparts/hooks.py`, `bikeparts/patches.txt`, `bikeparts/patches/install_printing.py`, `bikeparts/setup.py` | Install formats and permissions and set the counter print default. |
| `bikeparts/public/js/item.js`, `bikeparts/public/js/counter_bill.js`, `bikeparts/translations/bn.csv` | Expose label and bill printing in English and Bangla. |
| `bikeparts/test_catalog.py`, `bikeparts/test_counter.py` | Exercise label rendering, POS barcode lookup by unit and sale and return printouts. |

The M4b return flow uses the following files.

| File | Responsibility |
| --- | --- |
| `bikeparts/returns.py`, `bikeparts/counter.py` | Build a credit note from the submitted sale, check permissions, quantities and approval limits, and guard direct submission. |
| `bikeparts/patches/install_returns.py`, `bikeparts/patches.txt`, `bikeparts/hooks.py` | Install the reason and refund method fields on existing and fresh sites. |
| `bikeparts/navigation.py`, `bikeparts/bikeparts/page/bike_shop/bike_shop.js` | Open the role-filtered Return screen, search for an original counter bill, or browse the matching invoice list. |
| `bikeparts/public/js/counter_bill.js`, `bikeparts/translations/bn.csv` | Group quantity and condition by product, collect refund details and show refund preview and history in English and Bangla. |
| `bikeparts/test_counter.py`, `bikeparts/test_m1.py` | Exercise refunds, damaged stock, stale submissions, manager approval and tile permissions. |
| `docs/field_map.md`, `docs/progress.md` | Record return fields and the manual acceptance check. |

| File | Responsibility |
| --- | --- |
| `bikeparts/counter.py` | Applies counter posting rules, checks item prices, records overrides and cancellations, and reads sales history with user permissions. |
| `bikeparts/hooks.py` | Connects invoice and customer events, page and form scripts, history requests, and fresh installation. |
| `bikeparts/setup.py` | Seeds the counter profile with discount and partial-payment support. |
| `bikeparts/patches/install_counter.py`, `bikeparts/patches.txt` | Installs counter permissions and updates existing profiles and customer price defaults. |
| `bikeparts/navigation.py` | Shows Sell to selling roles with page and submit access. |
| `bikeparts/public/js/counter.js`, `bikeparts/public/css/counter.css` | Style the Sell screen and counter-opening dialog, explain the opening float, and support keyboard checkout, price-tier selection and product search focus. |
| `bikeparts/public/js/counter_bill.js` | Collects the cancellation reason and confirmation on a submitted counter bill. |
| `bikeparts/wording.py`, `bikeparts/translations/bn.csv` | Supplies English and Bangla counter wording. |
| `bikeparts/test_counter.py` | Exercises posting, history, permissions, split tender, walk-in credit blocking and cancellation. |
| `bikeparts/test_m1.py`, `bikeparts/test_customers.py` | Check updated navigation, profile permissions and customer price defaults. |
| `docs/field_map.md`, `docs/progress.md` | Record the counter fields and verification status. |
| `bikeparts/patches/grant_counter_closing.py` | Lets Cashier and Shop Manager submit the counter closing. |
