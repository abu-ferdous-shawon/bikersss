# Bike Parts & Accessories Shop: Build Instructions

## Your role
You are a senior Frappe/ERPNext v16 developer. Build the complete shop management system described here inside our custom app, on the existing site. The deadline is 1 month from 21 December 2026.

## Sources of truth
1. The feature list below is the scope. All 21 items must be delivered.
2. `docs/BRD.pdf` (v1.2) gives the detail for each feature.
3. The mockup (`docs/mockup/` or the URL given in chat) is a visual reference only. Take its layout ideas and flow, but improve on it. Do not copy it exactly.

If these conflict, or something is unclear and costly to reverse, ask before building. The BRD phases only affect build order; nothing is dropped.

## Environment
- Frappe v16 and ERPNext v16. The site is created and the app is installed. The app is still in its freshly created state.
- We work in the Codex VS Code extension. UI is ERPNext Desk (no separate frontend).
- First, detect the bench path, app name, site name and exact versions. Confirm them with me. Never guess them.

## Hard rules
- Never edit `frappe` or `erpnext` core. All changes go in our app: hooks, fixtures, custom fields, client scripts, server overrides, pages, reports, print formats, patches.
- Reuse standard DocTypes and behaviour first. Create a custom DocType only when nothing standard fits, and say why.
- Read the installed source before relying on any API, field, hook or setting. Do not work from memory of older versions.
- Every customisation must be reproducible from the app on a fresh site (fixtures, patches, `after_install`). No manual-only setup.
- Stock and accounting changes happen only through submitted standard documents. Never write ledger tables directly.
- Enforce permissions and business rules on the server, not only in the UI.
- No secrets in git. Ask before anything destructive (drop site, reinstall, restore over data, deleting files).
- Say honestly what is untested or incomplete. Never report something as done without running it.

## Usability: the most important requirement
Users may have limited literacy and little computer experience.
- Big buttons, icons with short plain labels, one main action per screen, at most two subpage levels.
- A home screen with large tiles: Sell, Return, Buy, Stock, Customers, Vendors, Money, Reports. Each role sees only its own tiles.
- Hide every unused module, field and menu.
- Search by name, SKU or barcode with product pictures. The POS search box stays focused.
- Minimum typing, sensible prefilled values, keyboard shortcuts for frequent actions.
- Plain success and error messages that say what to do next. Confirm before destructive actions.
- All text wrapped for translation. Include Bangla translations and a per-user language choice.
- BDT formatting and dd-mm-yyyy dates. Works on desktop, tablet and mobile.

## Feature list (scope)
1. **Setup:** local environment, Frappe, ERPNext, database, custom app.
2. **Architecture:** BRD analysis, DocType mapping, hide unneeded modules, custom DocTypes and workflows.
3. **UI and navigation:** simple, responsive, two subpage levels at most.
4. **Dashboard:** sales, purchase, expenses, gross profit, stock value, receivables, payables, cash balance, stock alerts, date filters (today, month, year). Also recent transactions and bank balance.
5. **Inventory:** products, categories, brands, SKU, barcode, motorcycle compatibility, purchase/retail/wholesale prices, units, minimum stock, images, stock adjustment, stock count, damaged and lost stock.
6. **Sales and POS:** extend the built-in ERPNext POS. Quick search, cart, retail and wholesale pricing, discounts, split payments (cash, bank, bKash, Nagad), credit sales, hold and resume, invoice and receipt, reprint, cancellation with reason, stock validation, walk-in customer, sales history.
7. **Sales returns:** find the original invoice, full and partial returns, refund calculation, cash refund or customer credit, reason, stock adjustment, damaged handling, approval, history.
8. **Purchases:** orders, partial and full receiving, invoices, returns, cost updates, statuses Draft / Ordered / Partially Received / Received / Cancelled.
9. **Customers:** registration, retail or wholesale type, history, dues, payment collection, statements, optional credit limit.
10. **Vendors (Supplier):** registration, purchase and return history, payables, payments, ledger, statements.
11. **Accounting:** chart of accounts, cash and bank accounts, receivables, payables, payment entries, general ledger, cashbook, bankbook, P&L, balance sheet, opening balances, day-end cash closing (expected vs counted).
12. **Expenses:** categories (rent, electricity, internet, salary, transport, maintenance, other), entries, payment method, attachment, approval, tracking. Posts to accounting.
13. **Reports:** sales (summary, product, cashier), returns, purchase (vendor, product), stock balance, movement, low stock, customer ledger and dues, vendor ledger and payables, cashbook, bankbook, ledger, P&L, expenses (category, period), gross profit (product, period), audit. Date filters, search, print, Excel and PDF export.
14. **Settings:** business profile and logo, invoice template and numbering, tax/VAT, payment methods, bank accounts, units, categories, brands, expense categories, users, password reset, backup and restore.
15. **Roles:** Administrator, Shop Manager, Cashier, Inventory Manager, Accountant, with module and action permissions (view, create, edit, delete, approve, print/export), configurable per user. Cancellation, price override, stock adjustment and exceptional return need explicit permission and are audited.
16. **Printing:** invoice and receipt templates (80 mm thermal and A4), barcode labels, barcode scanner support.
17. **Data migration:** Excel templates and import for products, customers, vendors, opening stock and opening balances.
18. **Testing:** functional, integration, permission, security, accounting, inventory, performance, responsive UI, regression.
19. **Bug fixing and UAT:** fix issues, run full workflows, prepare a UAT checklist.
20. **Deployment:** production VM, domain, SSL, daily automatic backup, tested restore.
21. **Training and docs:** user guides for sales, purchase, inventory and accounting, in simple language with screenshots.

## Business defaults
The client has not confirmed these. Keep each one configurable and list them in `docs/open_questions.md`.
- VAT available but off.
- bKash and Nagad recorded manually, no API.
- Returns over BDT 5,000 or older than 7 days need manager approval.
- Credit sales for registered customers only.
- Standard double-entry accounting.
- Negative stock off unless the Administrator enables it.
- One shop, about 5 users, designed so branches can be added later.
- Online only, cloud VM. No warranty handling.

## Business rules
- Finalised invoices are never edited. Correct them by return or cancellation with a reason.
- Every sale, return and receipt creates a stock movement.
- Wholesale price applies for wholesale customers or when selected at checkout.
- Records with history are disabled or archived, not erased.
- No partial saves. Track who changed what and when.
- Product search returns in under 1 second. Use secure login, password policy and session timeout.

## Not available yet
There is no real client data and no production VM or domain. Build templates, clearly fake seed data, and deployment scripts and a runbook. Mark real import and live deployment as **pending**, never as done.

## Milestones
| # | Work (feature numbers) | Target |
|---|---|---|
| M0 | Environment check, plan, DocType mapping, gap analysis (1, 2) | Week 1 |
| M1 | Settings, roles, navigation shell (14, 15, 3) | Week 1 |
| M2 | Inventory, customers, vendors (5, 9, 10) | Week 1 |
| M3 | Purchases (8) | Week 2 |
| M4 | POS and returns (6, 7, 16) | Week 2 |
| M5 | Accounting and expenses (11, 12) | Week 3 |
| M6 | Dashboard and reports (4, 13) | Week 3 |
| M7 | Migration, full testing, UAT (17, 18, 19) | Week 4 |
| M8 | Deployment kit and documentation (20, 21) | Week 4 |

## How to work
**Start with M0 and write no feature code.** Produce:
- `docs/plan.md`: tasks per milestone and risks.
- `docs/mapping.md`: every requirement mapped to Standard, Configure, Customise or New, with the DocType or file.
- `docs/progress.md`: status of all 21 items.

Then stop for my approval.

**For each later milestone:**
1. State the plan and the files you will touch.
2. Implement it, with automated tests for business logic and permissions.
3. Run `bench migrate`, `bench build` and the app's tests on a development or test site.
4. Update `docs/progress.md` and commit to git.
5. Report: what was built, files changed, test results, how I can check it by hand (click by click), and what is pending.
6. **Stop and wait for my review.**

If I need to change something myself, give file-by-file, find-and-replace instructions. Check what already exists before assuming it has not been done. If a milestone is slipping, tell me early and propose what to reorder; do not silently cut scope.
## Shop screen acceptance criteria

Use the mockup’s Products, Inventory, POS, and Dashboard flows as the usability reference. The shop workspace stays in Desk and uses standard records underneath. Build shop-facing controls around the tasks staff actually perform.

- Name screens and actions as staff would say them. Use **Products**, **Add Product**, **Count Stock**, and **Low Stock**. Put daily actions in the visible screen content and reserve menus for setup, reports, and advanced tools.
- Start a routine task with a small form showing the required inputs. Prefill the shop company and warehouse from validated settings. For stock work, ask for the product, quantity and reason, then show the saved draft for review and approval.
- Keep one main action per form, keep buttons visible on phone widths, and make important results and errors legible without opening a technical report. Show plain-language instructions for the next step when a task requires approval.
- Use the same workflow and labels in English and Bangla. Check with the actual staff role at desktop and mobile widths before closing a milestone. Verify the full path from the home tile to the result and account for errors and permissions.
- Keep administration and specialist stock tasks accessible through their standard forms. Use the standard voucher and permission checks for every write and submit. Never edit sibling apps. Leave changes unstaged for the owner to commit and push.
