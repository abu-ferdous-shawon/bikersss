# Bike Parts & Accessories Shop: Build Instructions

## Your role
You are a senior Frappe/ERPNext v16 developer. Build the complete shop management system described here inside our custom app, on the existing site. The deadline is 1 month from 21 December 2026.

## Sources of truth
1. The feature list below is the scope. All 21 items must be delivered.
2. `docs/Bike_Parts_Accessories_BRD_v1.2.pdf` (v1.2) gives the detail for each feature.
3. UI reference: https://automobile-frontend-one.vercel.app/ (a demo of a similar product). Only its login and landing pages are public. They show a 12-tile module structure (Dashboard, Sales & POS, Purchase, Products, Inventory, Customers, Suppliers, Accounts, Expenses, Reports, Users & Roles, Settings) and a role-based login. Take the idea of a clean, tile-based, role-based, simple site. Do not copy it: use our own layout, wording and branding, and none of the other company's logo, text or images. If the BRD's `Bike_Shop_UI_Mockup` is added under `docs/mockup/`, treat it the same way.

Follow the latest user prompt where it conflicts with this file. Ask before destructive steps. The BRD phases only affect build order; nothing is dropped.

## Environment
- Frappe v16 and ERPNext v16. The site is created and the app is installed. Audit and preserve the existing implementation.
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
The shop is small and its users have limited literacy and little computer experience. The result must feel like a simple purpose-built shop website, not ERPNext. It is still built on Desk.

**Look and navigation**
- After login, each role lands on its own home page of large tiles with an icon and a short plain label: Sell, Return, Buy, Products, Stock, Customers, Suppliers, Money, Expenses, Reports, Settings. Each role sees only its own tiles. Include Administrator. Hide tiles until their feature works. Stock has a separate screen for Low Stock, Count Stock, Damaged Stock and Lost Stock.
- Hide everything unused: standard modules, workspaces, sidebar items, report links, and the Desk search shortcuts that lead to ERPNext screens we do not use.
- Use a clean, branded, mobile-friendly look: large buttons, large text, high contrast, one main action per screen, at most two subpage levels.
- Product search by name, SKU or barcode, with pictures. The POS search box stays focused.
- Plain wording everywhere, in a shop's language: say "Supplier", "Sell", "Money received", not "Sales Invoice", "Payment Entry" or "Journal Entry". Rename labels through the app.
- Plain success and error messages that say what to do next. Replace raw Frappe errors with friendly ones. Confirm before destructive actions.
- All text wrapped for translation, with Bangla translations and a per-user language choice. BDT formatting and dd-mm-yyyy dates. Works on desktop, tablet and mobile.
- No demo logins in production. Quick-fill demo logins are allowed in development only.

## Keep only the necessary fields (hard requirement)
ERPNext DocTypes carry many fields this shop does not need. For every DocType a user can see, keep only the fields that the features above need.
- Method: for each DocType, list the fields each feature uses, hide everything else, and record it in `docs/field_map.md` (columns: DocType, field, keep or hide, reason, default value).
- Do the hiding in the app, through fixtures such as Property Setter, Custom Field and Custom DocType, so a fresh site gets the same result. Prefer Customize Form-style Property Setters over editing core.
- Hide unused inputs through fixtures. Never hide a field that stock or accounting logic needs. If a mandatory field is hidden, give it a default (company, currency, warehouse, cost center, price list, naming series, accounts, tax template, posting date) set by hooks or client and server scripts, so users never see it.
- Each form shows a short single column of essential fields, with the rest hidden. Use Quick Entry and a minimal list view (only the few columns that matter) and a short filter set.
- Use a custom Desk page or a simplified form only where a standard form cannot be made simple enough (POS home, dashboard, return flow).
- Enforce these field counts on the main screens: Product up to 10 (name, brand, category, SKU, barcode, unit, cost price, retail price, wholesale price, minimum stock, plus bike compatibility and image), Customer up to 8, Supplier up to 7, Expense up to 7. Justify anything beyond that in `docs/field_map.md`.
- Never remove fields from reports or print formats that accountants need to reconcile (ledger, tax, totals).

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
10. **Suppliers:** registration, purchase and return history, payables, payments, ledger, statements.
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
- `docs/field_map.md`: the proposed keep/hide field list for every DocType in scope.
- `docs/screens.md`: for each role, the home page tiles and the list of screens with their essential fields (text sketch is enough).

M0 is a documentation-only audit of the existing M0–M2 work. Update plan, mapping, progress, open questions, field map and screens with the gaps and proposed files. Stop for approval.

**For each later milestone:**
1. State the plan and the files you will touch.
2. Implement it, with automated tests for business logic and permissions.
3. Run `bench migrate`, `bench build` and the app's tests on a development or test site. Check that no unneeded field, menu or standard-ERPNext wording shows on the screens you built.
4. Update `docs/progress.md`, suggest a commit message and leave edits unstaged for the owner.
5. Report: what was built, files changed, test results, how I can check it by hand (click by click), and what is pending.
6. **Stop and wait for my review.**

If I need to change something myself, give file-by-file, find-and-replace instructions. Check what already exists before assuming it has not been done. If a milestone is slipping, tell me early and propose what to reorder; do not silently cut scope.

M1 covers features 14, 15 and 3. Give Shop Manager product and inventory management, and ship existing-site permission changes through new patches. M2 covers features 5, 9 and 10. Add Product must persist all inputs together or roll back. Include supplier registration and history. Payment posting and full reports remain in M5/M6. Stop after each stage for approval. This rework ends at M2.

After M1 and M2, run migration, build and all app tests, including server business rules and permissions. Check Administrator, Shop Manager, Cashier, Inventory Manager and Accountant at desktop and mobile widths in English and Bangla. Report files, actual results, click-by-click checks and pending or untested items.
