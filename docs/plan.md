# M0 implementation plan

## Verified environment

| Item | Detected value |
| --- | --- |
| Bench | `/home/shawon/office/my-bench` |
| App and worktree | `bikeparts` 0.0.1, `/home/shawon/office/my-bench/apps/bikeparts` |
| Target site | `bike_parts.skl`, the site listing `bikeparts` as installed |
| Frappe | 16.67.1, `version-16`, local commit `ecba56a` |
| ERPNext | 16.63.0, `version-16`, local commit `316a03a` |
| Other app on target site | HRMS 16.60.3 |
| Database | MariaDB 11.8.6, reachable through the target site |
| Existing setup | One Company, zero POS Profiles, POS Settings invoice type is Sales Invoice |

`bench version`, `bench --site all list-apps` and read-only site queries verified these values. The app is a scaffold with hooks and patches files. M0 uses [agent.md](../agent.md), the [11-page BRD v1.2](Bike_Parts_Accessories_BRD_v1.2.pdf), the [mockup](https://automobile-frontend-one.vercel.app/) and the locally installed source. The mockup review used public page HTML and the client bundle for the return screen. Browser interactions and rendered responsiveness remain to be verified during implementation.

## Delivery schedule

Week 1 starts 21 December 2026. The one-month target is 21 January 2027, with 18–21 January reserved for final fixes, acceptance follow-up and handover. Feature numbers refer to the local build instructions.

| Milestone | Target | Tasks and exit checks |
| --- | --- | --- |
| M0 · 1, 2 | Week 1, 21–27 Dec | Verify site and source, review all requirements and the mockup, map standard and app-owned work, document risks and decisions. Owner approves planning before M1. |
| M1 · 14, 15, 3 | Week 1, 21–27 Dec | Establish reproducible company defaults, BDT, time zone, date and language, payment accounts and baseline POS Profile, shop settings, user roles and permissions, and role-specific Desk navigation. Verify allowed and denied direct access with representative users. Backup execution and restore verification land in M8. |
| M2 · 5, 9, 10 | Week 1, 21–27 Dec | Configure item catalog, price lists, customers and suppliers, warehouses and reorder levels. Add compatibility and stock-count, adjustment and loss flows. Validate inventory history, customer and supplier links and restrictions. M5 and M6 finish payment and reporting views. |
| M3 · 8 | Week 2, 28 Dec–3 Jan | Reuse Purchase Order → Purchase Receipt → Purchase Invoice and linked returns. Show shop receiving statuses alongside the standard lifecycle. Verify two partial receipts reaching full receipt, one purchase return and a supplier balance with no duplicate stock posting. Confirm the cost rule before enabling price updates. |
| M4 · 6, 7, 16 | Week 2, 28 Dec–3 Jan | Extend Desk POS for simple checkout, pricing, registered credit, hold and resume, returns, cancellation and printing. Verify stock and ledger at checkout, cash and customer-credit refunds, no resale of damaged goods, cashier permissions, repeat submissions, and concurrent last-unit sales. Verify receipt and label output with available devices. |
| M5 · 11, 12 | Week 3, 4–10 Jan | Finish chart of accounts and opening methods, due collections and supplier payments, cashbook and bankbook filters, close and reconcile the drawer, and deliver expense entry and approval. Reconcile cash, receivables, payables, inventory valuation and expense entries on a fake-data test site. Baseline accounts are needed in M1 for the M3/M4 tests. |
| M6 · 4, 13 | Week 3, 4–10 Jan | Build the dashboard and register gaps, configure standard reports, and exercise filters, search, print, Excel and PDF. Reconcile totals against submitted vouchers, stock and GL, and verify role restrictions on both results and exports. |
| M7 · 17, 18, 19 | Week 4, 11–17 Jan | Create Excel templates and clearly fake seed data, test staged imports and opening balances, run the full test matrix, fix defects and prepare the UAT checklist. Record client UAT and real import separately from fake-data rehearsal. |
| M8 · 20, 21 | Week 4, 11–17 Jan | Prepare deployment scripts, configuration and runbook for VM, DNS, HTTPS and daily automated backups. Rehearse restore on a disposable site and deliver screenshot guides for sales, purchase, stock and accounting. Record live deployment as pending while VM and domain are unavailable. |

## Architecture and verification

- Run the app in ERPNext Desk. Use a home with Sell, Return, Buy, Stock, Customers, Vendors, Money and Reports tiles. Keep each route within two subpage levels and enforce equivalent permissions at the document and server entry points. Keep the existing ERPNext POS and reuse standard forms, reports and print paths.
- Use the mockup’s product grid beside the cart, visible stock and prices, short payment choices, invoice-first returns, purchase status filters, and summary cards with date switches. On smaller screens, keep search and the checkout action within reach. Restore search focus after the cashier finishes interacting with a control. Use pixels and click counts from cashier testing to tune the layout.
- Keep the current Sales Invoice mode for new checkout. Require the stock-updating POS profile, compare real Stock Ledger and General Ledger rows at submit, and use the standard POS Opening and Closing Entries. Account separately for any historical POS Invoice records or consolidated invoices when reporting.
- Use Company, Warehouse and Cost Center filters consistently from first release. Separate sellable and damaged stock, and preserve SKU and historical links. Standard submitted documents post stock, payments and accounting. Group related submissions that must succeed together in the same server transaction and test repeat or concurrent requests.
- Ship app-owned settings, translations, print formats, reports and server guards through fixtures, install steps and patches. Use filtered fixtures and idempotent setup for installation and migration. Configure customer-specific identities, physical device settings and production secrets through the deployment process.
- Before each later milestone review, run `bench migrate`, `bench build` and app tests on a development or test site. Record results, manual checks and pending work, update [progress.md](progress.md), commit the milestone and stop for review.

## Risks and decisions

| Risk | Plan |
| --- | --- |
| Review time within the four-week schedule | Obtain M0 approval, owner answers and quick milestone reviews. If a dependency slips, move independent configuration and testing forward and flag the impact on dates. Retain all 21 features. |
| Immediate posting, POS billing and customer credit | Run a signed-off test matrix for paid, split, partial, zero-paid and walk-in transactions. Verify customer-specific payment allocation, credit limits and the stock effect before adding custom checkout controls. |
| Refund, cancellation and damaged goods | Reconcile stock quantities, valuation and GL for resellable and damaged returns. Verify return quantity caps, approval boundaries and repeat use of the same original row. Test cancellation with linked payments and closed sessions and direct customers to a return where the standard dependency chain blocks cancellation. |
| Drawer close differs from company cash balance | POS closing totals come from the session. Decide how due collections, expenses or transfers through the same physical drawer will be attributed and verify expected versus counted amounts with those movements included. |
| Cost and reporting definitions | Confirm received-cost rules, valuation and expense timing. Define gross profit from sales and COGS with original return costs, and specify net sales, cash and bank boundaries and as-of dates. Prevent duplicate aggregation of invoice families. |
| Permissions and archive policy | Use dedicated roles for sensitive actions, deny unauthorised direct submissions and exports, and test role combinations. Preserve historical master records through disabling or archiving. |
| Catalog size, slow network and checkout retries | Measure search from keystroke or scan to results against the under-one-second target using agreed catalog size and devices. Exercise concurrent cashiers and retry or lost-response handling with one posted invoice per checkout. |
| Print, migration and go-live | Confirm peripherals and collect sample exports early. Use fake data and local restore rehearsal while client data, production VM and domain remain unavailable. Record actual import, live deployment and owner sign-off when they occur. |

See [mapping.md](mapping.md) for source evidence and [open_questions.md](open_questions.md) for provisional defaults and owner decisions.
