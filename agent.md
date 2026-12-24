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
- Update `docs/progress.md` and `docs/code_map.md` as you go (see Token discipline).
- Suggest a commit message and leave edits unstaged.
- Report in 15 lines or fewer: what was built, files changed, actual test results, click-by-click manual check, what is pending or untested.
- Stop after each stage and wait for my approval.
- If I must change something myself, give file-by-file find-and-replace steps. Check what exists before assuming it is unbuilt.
- If a stage slips, tell me early and propose what to reorder. Do not silently cut scope.

## Token discipline (strict)
Exploration is the main cost. Follow these:
1. **Known facts first.** Read `docs/dev_env.md` (bench path, site, commands, tools) and `docs/code_map.md` (one line per file in our app) before searching. Do not rediscover them.
2. **No whole-file dumps.** Never `cat` a file over 60 lines. Use `rg -n` with `-m 10`, or `sed -n 'A,Bp'`. Read each file at most once per stage and keep notes in your plan instead of re-reading. For ERPNext or Frappe source, run one targeted `rg` per question and limit output with `| head -20`.
3. **No browser automation.** Do not look for Chromium, Playwright, Node or Windows browsers, and do not probe ports. I check the UI by hand. Instead, give me the click-by-click checklist.
4. **Edit, don't rewrite.** Create files and change them with patch edits, not shell heredocs followed by Python string replacements. Write each file once, correctly.
5. **Run only what changed.**
   - `bench migrate` only if you changed patches, fixtures or DocTypes.
   - `bench build` only if you changed JS or CSS.
   - Run only the new or affected tests while developing. Run the full suite once, at the end of the stage.
   - Send long output to a log file and show only `tail -5` or the failing lines.
6. **One task at a time.** Split a stage into tasks, finish and test one before opening the next. If a task needs more than about 10 commands to understand, stop and ask me.
7. **Keep maps current.** When you add or change a file, update its line in `docs/code_map.md`. Do not paste file contents into reports.

## Current stage
**M4: POS and returns (features 6, 7, 16).** M0 to M3 are complete and approved; preserve them. Before writing code, read `docs/progress.md` and `docs/code_map.md`, plus only the BRD sections on POS, returns and printing. List anything earlier stages left pending that M4 depends on (products, prices, customers, payment methods, permissions, tiles). Then state the plan and files, and wait for my go-ahead.

Work in three parts. Finish, test and report each, then stop for approval before the next:

**M4a. Sell (feature 6).** Extend the built-in ERPNext POS behind the "Sell" tile.
- Quick search by name, SKU or barcode with pictures; search box stays focused.
- Cart, retail and wholesale pricing, discounts, split payments (cash, bank, bKash, Nagad), credit sales, hold and resume, walk-in customer.
- Stock validation (negative stock off by default), invoice and receipt, reprint, cancellation with reason, sales history.
- Price override and cancellation need explicit permission and are audited.
- Plain wording and minimal fields per `docs/field_map.md`, defaults set in code.

**M4b. Return (feature 7).** Behind the "Return" tile.
- Find the original invoice, full and partial returns, refund calculation, cash refund or customer credit, reason, stock adjustment, damaged-goods handling, history.
- Approval by a manager for returns over BDT 5,000 or older than 7 days (configurable, see `docs/rules.md`).

**M4c. Printing (feature 16).**
- Invoice and receipt templates for 80 mm thermal and A4, barcode labels, barcode scanner support.

Rules for M4:
- Use standard Sales Invoice / POS Invoice and returns through standard documents. Never write stock or ledger tables directly.
- Show the Sell and Return tiles only to the roles that may use them, and only once they work.
- Customer payment collection, receivables reports and day-end cash closing stay in M5 and M6.
- Changes for the existing site ship as new patches.

At the end of each part: run migration and build only if needed, run the tests for what changed, then give me the click-by-click checklist for each role, in English and Bangla, at desktop and mobile widths. Run the full app test suite once at the end of M4c. Do not use browser automation.

Next stages, in order (see `docs/milestones.md`): M5 Accounting and expenses, M6 Dashboard and reports, M7 Migration and testing, M8 Deployment and docs. Do not start one until I name it.