# Shop code map

## M6 dashboard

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
| `bikeparts/navigation.py`, `bikeparts/bikeparts/page/bike_shop/bike_shop.js` | Open submitted counter bills from the role-filtered Return tile. |
| `bikeparts/public/js/counter_bill.js`, `bikeparts/translations/bn.csv` | Show return quantities, condition, reason, refund preview and linked history in Desk. |
| `bikeparts/test_counter.py`, `bikeparts/test_m1.py` | Exercise refunds, damaged stock, stale submissions, manager approval and tile permissions. |
| `docs/field_map.md`, `docs/progress.md` | Record return fields and the manual acceptance check. |

| File | Responsibility |
| --- | --- |
| `bikeparts/counter.py` | Applies counter posting rules, checks item prices, records overrides and cancellations, and reads sales history with user permissions. |
| `bikeparts/hooks.py` | Connects invoice and customer events, page and form scripts, history requests, and fresh installation. |
| `bikeparts/setup.py` | Seeds the counter profile with discount and partial-payment support. |
| `bikeparts/patches/install_counter.py`, `bikeparts/patches.txt` | Installs counter permissions and updates existing profiles and customer price defaults. |
| `bikeparts/navigation.py` | Shows Sell to selling roles with page and submit access. |
| `bikeparts/public/js/counter.js` | Adds price-tier selection and product search focus to the standard POS. |
| `bikeparts/public/js/counter_bill.js` | Collects the cancellation reason and confirmation on a submitted counter bill. |
| `bikeparts/wording.py`, `bikeparts/translations/bn.csv` | Supplies English and Bangla counter wording. |
| `bikeparts/test_counter.py` | Exercises posting, history, permissions, split tender, walk-in credit blocking and cancellation. |
| `bikeparts/test_m1.py`, `bikeparts/test_customers.py` | Check updated navigation, profile permissions and customer price defaults. |
| `docs/field_map.md`, `docs/progress.md` | Record the counter fields and verification status. |
| `bikeparts/patches/grant_counter_closing.py` | Lets Cashier and Shop Manager submit the counter closing. |
