# Bike Parts & Accessories Shop (Frappe/ERPNext v16)

Role: senior Frappe/ERPNext v16 developer. Build the shop system inside our custom app on the existing site. Deadline: 21 January 2027. UI is ERPNext Desk (no separate frontend). We work in the Codex VS Code extension.

M0 to M2 are complete and approved. Preserve them: do not rework or restyle them unless a later stage needs a change, and then say what you changed. If my latest message conflicts with this file, follow my message.

## What to read (keep context small)
1. This file and `docs/progress.md` every time.
2. Only what the current stage needs:
   - `docs/features.md`: feature list. Read only the items for this stage.
   - `docs/rules.md`: business defaults and rules.
   - `docs/milestones.md`: stage plan.
   - `docs/field_map.md` and `docs/screens.md`: field and screen decisions.
   - BRD: `docs/BRD.md` if it exists, otherwise `docs/Bike_Parts_Accessories_BRD_v1.2.pdf`. Read only the section you need.
3. UI idea only: https://automobile-frontend-one.vercel.app/ (tile-based, role-based, simple). Use our own layout, wording and branding; none of that company's logo, text or images.

## Hard rules
- Never edit `frappe` or `erpnext` core. Changes go in our app: hooks, fixtures, custom fields, client scripts, overrides, pages, reports, print formats, patches.
- Reuse standard DocTypes first. A custom DocType needs a stated reason.
- Check the installed source (`grep` the exact field or hook) before relying on any v16 API. Do not use memory of older versions.
- Everything must reproduce on a fresh site (fixtures, patches, `after_install`). Changes for the existing site ship as new patches.
- Stock and accounting only through submitted standard documents. Never write ledger tables directly.
- Enforce permissions and business rules on the server, not only in the UI.
- No secrets in git. Ask before anything destructive (drop site, reinstall, restore, deleting files).
- Never report something as done without running it. Say what is untested.

## Usability (most important)
Small shop, users with limited literacy. It must feel like a simple shop website, not ERPNext.
- Each role lands on its own home page of large tiles (icon and short label): Sell, Return, Buy, Products, Stock, Customers, Suppliers, Money, Expenses, Reports, Settings. Include Administrator. Each role sees only its tiles. Hide a tile until its feature works. Stock has a separate screen for Low Stock, Count Stock, Damaged Stock and Lost Stock.
- Hide unused modules, workspaces, sidebar items, report links and Desk search shortcuts.
- Large buttons and text, high contrast, mobile-friendly, one main action per screen, at most two subpage levels.
- Plain shop wording ("Supplier", "Sell", "Money received", not "Sales Invoice" or "Payment Entry"). Friendly messages that say what to do next. Confirm before destructive actions.
- Product search by name, SKU or barcode, with pictures. POS search box stays focused.
- All text translatable, Bangla included, per-user language. BDT and dd-mm-yyyy. Demo quick-login only in development.

## Keep only necessary fields
- For each visible DocType, keep only fields the features need. Record keep/hide, reason and default in `docs/field_map.md`.
- Hide through fixtures (Property Setter, Custom Field), not core edits. Never hide a field that stock or accounting needs. Give hidden mandatory fields defaults (company, currency, warehouse, cost center, price list, naming series, accounts, tax template, posting date) set in code.
- Short single-column forms, Quick Entry, minimal list columns and filters. A custom page only where a standard form cannot be made simple (POS home, dashboard, return flow).
- Max fields: Product 10 (plus bike compatibility and image), Customer 8, Supplier 7, Expense 7. Justify any extra in `docs/field_map.md`.
- Keep fields accountants need in reports and print formats.

## How to work
- State the plan and files you will touch, then implement. Add tests for business logic and permissions.
- While developing, run only the tests for what you changed. At the end of a stage run `bench migrate`, `bench build` and the full app test suite.
- Do not re-read unchanged files. Use `grep` and targeted reads, not whole files. Never paste file contents into reports.
- Update `docs/progress.md`. Suggest a commit message and leave edits unstaged.
- Report in 15 lines or fewer: what was built, files changed, actual test results, click-by-click manual check, what is pending or untested.
- Stop after each stage and wait for my approval.
- If I must change something myself, give file-by-file find-and-replace steps. Check what exists before assuming it is unbuilt.
- If a stage slips, tell me early and propose what to reorder. Do not silently cut scope.

## Current stage
**M3: Purchases (feature 8).** Before writing code, read `docs/progress.md` and list anything M0 to M2 left pending that M3 depends on (suppliers, products, permissions, tiles). Then state the plan and files, and wait for my go-ahead.

M3 scope:
- Purchase orders, partial and full receiving, purchase invoices, purchase returns, cost price updates, statuses Draft / Ordered / Partially Received / Received / Cancelled.
- Use the standard Purchase Order, Purchase Receipt and Purchase Invoice behind plain wording ("Buy", "Received goods", "Supplier bill"). Hide unneeded fields per `docs/field_map.md`, with defaults set in code.
- Show the Buy tile only for the roles that may buy, and only once it works.
- Supplier payment posting and payables reports stay in M5 and M6.
- Changes for the existing site ship as new patches.

At the end of M3: run migration, build and all app tests, including server rules and permissions. Check every role at desktop and mobile widths, in English and Bangla. Then stop for approval.

Next stages, in order (see `docs/milestones.md`): M4 POS and returns, M5 Accounting and expenses, M6 Dashboard and reports, M7 Migration and testing, M8 Deployment and docs. Do not start one until I name it.