# Milestone progress

## Desktop shop buttons

Shop toolbar primary actions and dropdown arrows use teal. Refresh, More, filters, clear and sort buttons use a light green surface. The theme ships as a content-hashed Desk asset. Verified the development site's CSS hook, resolved link, compiled rules, asset build and shop-shell integration test. Visual verification in English and Bangla remains pending.

The desktop toolbar now styles both segments of Add Customer and equivalent shop actions directly. The build and shop-shell test passed. A selector check against representative toolbar markup matched the label and chevron and excluded Filter. Visual confirmation is pending.

At 1024px and wider, the solid primary action used by Add Customer and dialog saves uses a teal fill with white text. The app build, shop-shell test and published stylesheet check passed. Verified the Customer list uses the Desk solid primary button and the installed component reads the themed colour variables. English and Bangla desktop visual review is pending.

## UI redesign · Sell on desktop

The M4 Counter screenshot exposed a profile-name restriction on the desktop styles. Sell now applies its desktop layout for users with the Sell tile across their POS profiles. The build and split-sale test passed. The delivered POS script activated the desktop class for the M4 profile in a mocked controller check. Desktop visual confirmation is pending.

At widths of 1024px and above, the Bike Parts Counter places search and item group below the catalog heading, fits picture cards to the available space, and sizes the adjacent cart to the viewport with a scrollable item list and sticky checkout action. The app build, published stylesheet check and three focused counter tests passed on bike_parts.skl (pack barcode, split sale and customer price tier). Manual desktop checks in English and Bangla are pending, including a long cart and search focus after scanning.

## UI redesign · Dashboard

The Home Dashboard tile now opens `/desk/bike-shop/shop-overview`. The installed Desk router interpreted the previous destination as the Dashboard DocType list. The tile and router check reproduced the collision and verified the corrected destination. Build, site cache refresh and the focused Dashboard access test passed. Manual click verification is pending.

Dashboard places period totals and closing balances above authorized stock alerts and recent transactions. A failed load offers a retry for the selected period. The app build and three affected Dashboard integration tests passed on bike_parts.skl. The assembled Desk script rendered totals, omitted restricted stock alerts, showed empty activity and recovered from a failed request in a mocked DOM. English and Bangla desktop and phone review is pending.

## UI redesign · Home

After a manual check showed only the Counter heading, the card renderer moved into the Bike Shop page payload. The rebuilt development site passed three Home integration tests. Its assembled page script rendered 12, three and zero cards for corresponding permission inputs in a mocked DOM and routed every rendered card correctly. Desktop and phone visual confirmation is pending.

Home groups server-approved tasks into Counter, Goods, People and Shop management. Sell leads the counter column. Task cards include translated descriptions and the groups stack on phones. The final app asset build, JavaScript syntax checks, Bangla checks for all 16 descriptions and group labels, and three focused Home role/navigation tests passed on the development bench. Manual review at 1366px and 390px in English and Bangla is pending.

## Daily forms and lists

Applied shop-specific default columns for 15 record types on `bike_parts.skl`. Sales, purchasing, accounting and stock forms hide optional fields identified in the field map. Customer and supplier history rows open the underlying bill. Migration, asset build, both new installed-metadata tests and a mocked bill-history navigation and pagination check passed. Of the 52 existing integration tests, 51 passed. The locale test still expects the development site's disabled password-policy setting to be enabled. Desktop and phone visual review is pending.

## Products screen review

Products uses the Bike Shop style for the catalog list and item sections. Add Product groups identification and stock details, permitted prices and motorcycle fitment. Product actions wrap on phones. The asset build, all 12 catalog tests, JavaScript syntax checks, Bangla heading check and mocked role-based dialog checks passed. Desktop and phone visual review is pending.

## Stock screen review

Stock separates out-of-stock and low-stock alerts from count, damage and loss drafts. Each alert shows the product, SKU when distinct, quantity on hand and minimum. Adjustment dialogs explain which quantity to enter in English and Bangla. The app asset build, both inventory integration tests, JavaScript syntax checks and a mocked Stock page check passed. Desktop and phone visual review is pending.

## Return screen review

The Return tile opens a bill finder with a filtered list option. The return dialog identifies the original bill, groups each item's quantity and condition, and separates refund details. The asset build, JavaScript syntax checks, mocked bill-finder navigation and all 14 counter integration tests passed. Desktop and phone visual review is pending.

## Sell screen review

Sell uses the Bike Shop palette for the counter-opening instructions, product selector, cart and checkout action. The opening instructions are translated into Bangla. Product search and group selection stack on phones. The asset build, JavaScript syntax check, stylesheet publication check and all 14 counter integration tests passed on `bike_parts.skl`. Visual and keyboard review is pending.

## Home and Dashboard review

Home groups permitted shortcuts by task and highlights Sell beside Return. Dashboard has period-filtered amount cards, stock alerts and a dated transaction list. The Bike Shop asset build and JavaScript syntax check passed on the development bench. On `bike_parts.skl`, 51 of 52 integration tests passed. The locale test stopped at the site's disabled password-policy setting before its Bangla assertion. Desktop, phone and keyboard review in English and Bangla is pending.

## M1–M6 staff documentation

The [functionality reference](functionality.md) and [user manual](user_manual.md) document the implemented shop workflows. The instructions use the current tile and action names. The M6 test and acceptance status below applies to this edition.

## M6 parts 11 and 12 — shop reports and output checks

1. Open **Reports → Shop Stock Alerts** as Inventory Manager or Shop Manager and search by product or SKU. Quantities are current for the shop warehouse. For historical movements, use Stock Ledger.
2. Open **Shop Return Summary** as Shop Manager or Accountant. Choose dates and search by original bill or return number. The report totals submitted shop refunds in separate cash and customer-credit columns. **Shop Expense Totals** groups posted expenses by category for its date range.
3. Open **Shop Transaction Audit** as Shop Manager or Administrator. Search by document, user or reason. Rows link to readable vouchers and include recorded changes, timeline actions and cancellation reasons. New exceptional return approvals add a timeline event. System Managers with Activity Log access also see recorded user activity.
4. Select **Export → Excel** or **Print → PDF** where the role has access. Compare a filtered refund and the final total with the original credit note. Check the English and Bangla layouts on desktop and mobile, and print a page on the shop printer.

Migration and asset build passed. The report tests exercised role access, date and text filters, allowed Excel/PDF downloads and denied actions. Both files contained the BDT 100 cash refund and matching total. Credit refunds and recorded cancellation and approval events also passed. Of 50 full-suite tests, 49 passed. The existing M1 assertion failed because the site's password policy is disabled. Manual Desk, physical printer and fresh-site checks remain open.

## M6 parts 8–10 — stock alerts, recent transactions and standard reports

1. As Shop Manager, open **Dashboard**. Select **Low Stock** for positive quantities at or below their minimum, or **Out of stock** for zero or negative quantities. Both show the shop warehouse at the displayed time. Accountant-only users do not see stock alerts.
2. Choose a dashboard period. Under **Recent transactions**, select a voucher to open it. The list shows up to ten permitted submitted sales, purchase invoices, payments, journals, purchase receipts and stock entries across the shop company, ordered by posting date and then creation time.
3. Open **Bike Shop → Reports**. Accountant has fourteen standard reports, Shop Manager has the twelve business and stock reports, and Inventory Manager has the two inventory reports. Cashier has no Reports tile. Product and cashier views start grouped. Open **Money** for the individual cashbook and bankbook shortcuts.

Stock receipt and cancellation integration checks passed on bike_parts.skl. The standard reports were exercised under the three shop roles. The existing M1 password-policy assertion still finds the site setting disabled. English and Bangla checks on desktop and mobile, and export verification, remain pending.

## M6 part 7 — cash and bank balances

As Accountant or Administrator, open **Bike Shop → Dashboard** and choose **Cash balance** or **Bank balance**. Compare the displayed BDT amount with the closing balance of the filtered General Ledger. Today, Month and Year use the same ending date and show different movement periods. The tiles follow existing Money permissions and appear for account types with visible posting accounts. Manual desktop, mobile and Bangla checks remain pending.

## M6 parts 5 and 6 — customer receivables and supplier payables

Open **Bike Shop → Dashboard → Customer receivables** or **Supplier payables**. Each tile opens the matching company report as of the dashboard end date. Shop Manager has Journal Entry read access because ERPNext loads journal details for these reports. Migration and build passed. The settlement test on bike_parts.skl verified each balance rose by BDT 300, then fell to BDT 200 above baseline after partial payment and returned to baseline after settlement. The dashboard role and date-filter test passed. Manual English and Bangla Desk checks remain pending.

## M6 part 4 — closing stock value

Open **Bike Shop → Dashboard → Closing stock value** for the Stock Balance report by item and warehouse. Today, Month and Year all end today, so their closing value is the same. The report shows movements over the chosen period. Site migration, asset build and both focused tests passed. Selling one unit valued at BDT 40 reduced the dashboard value by BDT 40 for all three periods, matching the submitted stock ledger movement. Manual English and Bangla Desk checks remain pending.

## M6 part 3 — gross profit

Open **Bike Shop → Dashboard → Gross Profit** to inspect selling amounts and buying costs by invoice for the selected period. The dashboard sums the visible item lines from ERPNext's report with returned invoices included. Migration, asset build and both focused integration tests passed on bike_parts.skl. A submitted BDT 100 sale of stock valued at BDT 40 increased gross profit by BDT 60. Manager and Accountant access and Cashier denial passed. Manual Desk checks remain pending.

## M6 part 2 — dashboard expenses

Open **Bike Shop → Dashboard**, choose Today, Month or Year, and select **Expenses** to see the category totals for the same dates. The tile uses the Shop Expense Totals report's data and access checks. The expense integration test passed on bike_parts.skl for all four payment methods, including approval and cancellation. Manual Desk checks remain pending.

## M6 part 1 — dashboard sales and purchases

Shop Manager, Accountant and Administrator can open **Bike Shop → Dashboard**. Choose Today, Month or Year to see submitted net sales and purchases in BDT through today. Select either amount to inspect matching bills. Credit notes reduce totals. The dashboard and role tests passed on bike_parts.skl. The M1 module passed 11 of 12 tests. Its password-policy check found the site setting disabled. Manual Desk checks in both languages and at mobile widths remain pending.

## M5 part 6 — operating expenses

Migration and asset build succeeded on `bike_parts.skl`. All 46 app integration tests passed in 43.956 seconds. Test transactions reconciled cash and bank postings, receivables and payables, inventory value and expenses. Each expense payment method posted BDT 125 to the category and credited the mapped account. Cancellation reversed the voucher and removed the amount from category totals. Fresh installation, receipt upload and manual English and Bangla Desk checks on desktop and mobile remain unverified.

1. As Accountant, choose **Expenses → New**, enter the date, category, BDT amount, payment method and description. Attach a receipt if available. Save the draft.
2. As Shop Manager, open the draft, review the amount and receipt and **Submit** to approve and post. The submitted expense records its Journal Entry. Administrator can cancel an incorrect expense and reverse its voucher.
3. Open **Expenses → Shop Expense Totals**. Set both dates to the same day for daily totals, or select the month's or year's date range. Check a category against its posted vouchers. Drafts and cancelled expenses are excluded.
4. As Administrator, use **Settings → Accounts and Expense Categories** to add an expense posting account directly under the shop company's **Shop Expenses** group. New categories are available on the expense form.

Expenses paid through the physical drawer belong in the shift's other cash movements. Enter the payout as a negative amount and use the posted voucher as the reference. Supplier bills and subsequent settlements use the purchasing and payment workflows.

## M5 part 5 — day-end drawer closing

1. As the cashier who opened the shift, open **Sell → menu → Close the POS**. Count the physical cash and enter it under **Cash → Closing Amount**.
2. If cash moved through this drawer outside the POS bills, enter receipts minus payouts in **Other drawer cash** and list the posted voucher references. For example, a BDT 10 supplier payout from this drawer is −10. Leave bank transfers and movements from other drawers out of this amount.
3. Save and review **Expected Amount** and **Difference**. A negative cash difference is a shortage. Recount, correct any input errors and describe a remaining difference. Confirm the physical count and submit.

The closing voucher records the variance. Staff enter movement references manually. Any accounting adjustment requires a separate voucher.

Migration succeeded on `bike_parts.skl` and all 10 counter integration tests passed in 28.165 seconds. A fully refunded cash sale left the opening float intact. A split sale with a separate payout and a short count recorded the expected BDT 2 shortage. Manual English and Bangla Desk checks on desktop and mobile remain pending.

## M5 part 4 — cashbook and bankbook

As Accountant or Administrator, open **Money → Cashbook** for the cash account or **Money → Bankbook** for a bank or mobile-wallet account. The General Ledger starts with the selected company and account, from one month ago through today. Adjust **From Date** and **To Date** to review an earlier period. On a practice site, compare a posted customer cash receipt with its debit in the cashbook and a supplier bank payment with its credit in the bankbook.

On `bike_parts.skl`, three accounting tests and eleven role and setup tests passed. The accounting test ran the report as Accountant and checked account isolation and posted amounts for cash and bank. Desktop and mobile Desk checks in English and Bangla remain pending.

## M5 part 3 — customer collections and supplier payments

As Accountant, open **Customers → customer → Unpaid Bills → Receive Payment** or **Suppliers → supplier → Unpaid Bills → Pay Supplier**. Review the payment method, cash or bank account, paid amount and invoice allocation. Enter the transfer reference and date for bank payments. Save and submit. Reopen **Unpaid Bills** to check the balance and **Payment History** to see the posted voucher.

Migration and asset build succeeded on `bike_parts.skl`. Three accounting integration tests and one role test passed. The settlement test posted BDT 100 and then BDT 200 against each BDT 300 bill as Accountant, checking the remaining amount and both ledger sides for customer cash receipts and supplier bank payments. English and Bangla Desk checks at desktop and mobile widths remain pending.

## M5 part 2 — opening balances

Use Administrator and a single agreed opening date. Check existing opening vouchers before entering balances. On a practice site:

1. Open **Journal Entry → New**, select **Opening Entry**, the shop company and posting date. For positive cash and bank balances, debit the respective shop accounts and credit **Temporary Opening** for their total. Save and submit. Open **General Ledger** and filter by the voucher number to check both balances.
2. Open **Opening Invoice Creation Tool**, select the company and **Sales**. Add one row per unpaid customer bill with its customer, invoice reference, dates and remaining amount. Choose **Create Invoices** and check the submitted bill's outstanding amount. Repeat with **Purchase** for unpaid supplier bills.
3. Reconcile the cash and bank balances and each party's outstanding bills to the opening records. Review the Temporary Opening balance when the complete opening position has been entered.

Both accounting integration tests passed on `bike_parts.skl` in 2.619 seconds. The new test verified a BDT 300 cash and 700 bank opening journal, a BDT 250 customer balance and a BDT 400 supplier balance against submitted vouchers and ledger entries. Desk verification is pending.

## M5 part 1 — account setup verification

On `bike_parts.skl`, one targeted integration test passed. It verified active receivable and payable posting accounts, company cash and bank defaults, and separate payment accounts for Cash, Bank Transfer, bKash and Nagad. Opening balances, collections and payments, books and drawer closing, and expenses remain pending.

## M4c printing and scanner acceptance

The asset build and final migration succeeded on `bike_parts.skl`. The saved counter and invoice formats specify Receipt 80 mm and A4. The pack barcode test passed, including the sale unit and a conversion factor of two. The full app suite passed all 41 tests in 39.452 seconds. Physical output, manual Desk review and fresh-site installation remain unverified. No browser automation ran.

Use existing test records on `bike_parts.skl`. Repeat the Desk checks in English and Bangla at desktop and mobile widths.

1. As Cashier, open a submitted counter bill and choose **Print → Counter Receipt**. Select the 80 mm thermal roll and actual size (100%). Check the bill number, long item names, payment split and total against the bill. Reprint the same bill and compare both copies.
2. As Shop Manager, choose **Print → A4 Invoice** and print on A4. Check the right edge, totals and Bangla characters. Open a submitted return and check the original bill number, reason and refund amount. As Accountant, open a readable submitted counter bill and check its A4 reprint.
3. As Inventory Manager, open **Products → a product with a saved barcode → Print Barcode Labels**. Select actual size. The provisional label is 70 × 35 mm. Compare the printed SKU, unit and barcode digits with the product record.
4. As Cashier, open **Sell**, focus the product search and scan the physical label. Verify a single scan adds one of the labelled sale units to the cart. For a pack barcode, check the pack unit against the product's conversion factor. Clear the test cart. As Administrator, check access to both bill and label printing.
5. Record the printer and scanner models, actual media size, and any clipping, unreadable Bangla or misread barcode before signing off.

## M4b counter returns

Migration and the app asset build passed on `bike_parts.skl`. All seven counter tests and eleven M1 navigation/settings tests passed. The return checks include a damaged partial cash refund with stock and GL entries, stale quantity rejection, a registered customer's credit balance, direct submission rejection, Shop Manager submission, and both approval boundaries.

Return opens submitted counter bills for Administrator, Shop Manager and Cashier. Return Goods maps the selected original rows to an ERPNext credit note. Staff choose quantities, damaged or resellable condition, refund method and reason. The dialog shows the calculated refund before submission. Cash pays through the company cash account. Customer Credit applies to the registered customer's receivable. A Shop Manager or Administrator submits exceptions from the original bill. Return History lists the linked notes.

**Manual acceptance on the development site**

1. Repeat these checks in English and Bangla at desktop and mobile widths. As Cashier, go to **Bike Shop → Return**, find a paid test bill with two units and open **Return Goods**.
2. Enter one unit, select **Damaged Goods**, choose **Cash** and a reason, then **Review Refund**. Decline once and check that history is empty. Confirm the return and verify that one unit moved to Shop Damaged and cash decreased by the confirmed amount.
3. Reopen the original bill and check **Return History**. Return the remaining unit as resellable. On a registered customer's unpaid test bill, choose **Customer Credit** and check the lower outstanding balance.
4. As Cashier, attempt a return above the configured amount or age. As Shop Manager and then Administrator, open separate qualifying test bills and submit their returns. With default settings, BDT 5,000 and seven days are inclusive cashier boundaries.
5. As Inventory Manager and Accountant, verify the home page omits Return. Review fresh installation and tracked serial/batch goods separately. No automated browser checks were run.

## M4a counter sales · implementation awaiting verification

The Sell tile opens ERPNext POS for Administrator, Shop Manager and Cashier. The counter uses the existing stock-updating Sales Invoice, payment methods and draft workflow. The implementation enables split tender, discounts and registered-customer credit. Customer pricing follows the shop tier, with a price-list choice at checkout. Authorized rate overrides and reasoned cancellations add entries to the bill timeline. Shop Price Override and Shop Bill Canceller are individually assignable permissions.

The M4a patch, fresh-install hook and affected tests are in the app. Migration, asset build, integration tests, fresh installation and manual acceptance are pending. No browser automation was used.

## M3 purchases · 24 December 2026

Buy opens supplier orders for Administrator, Shop Manager and Inventory Manager. Managers order and bill. Inventory staff receive ordered products and can return them. The order list shows Draft, Ordered, Partially Received, Received or Cancelled and preserves ERPNext's hold and closure indicators. Stock bills require received goods. The price editor shows the latest eligible receipt cost in BDT per stock unit, separately from the editable buying price.

On `bike_parts.skl`, migration and build succeeded. All 32 app integration tests passed in 12.739 seconds. The M3 test covered partial and full delivery, role permissions, billing without duplicate stock, receipt cancellation and cost fallback, a goods return and a supplier credit. Chromium verified home tiles for all five roles in English and Bangla at widths 1366 and 390, order-list navigation for the three buying roles, and the short order dialog for both order creators. Temporary review accounts and sessions were removed. Administrator's language preference was set to English after the Bangla check.

**Owner check.** Open **Buy → Add Supplier Order**, enter a supplier and four units of a test product, save the draft and submit. Open **Create → Goods Received**, receive one unit, and check **Partially Received** on the order list. Receive the remaining three and check **Received**. Open a receipt, create its supplier bill, then inspect the cost under **Products → Pricing → Set Product Prices**. Verify a purchase return from the receipt and a debit note from the bill.

Browser checks covered navigation and the order-entry dialog. Posting was exercised through ERPNext integration tests. Fresh-site installation and owner acceptance remain pending.

## M1 combined review — navigation, settings and permissions

The server chooses tiles by role and read permission. Administrator sees Products, Stock, Customers, Suppliers and Settings. Shop Manager sees the first four. Inventory Manager sees Products and Stock. Cashier sees Customers. Accountant sees Customers and Suppliers. The latter two are read-only for Accountant. Later-milestone tiles are hidden.

Shop roles now receive a Desk boot configuration with the shop sidebar and reduced menus, including for Administrator. Desk search, its keyboard shortcuts, standard report shortcuts, bulk actions and form sidebars are hidden. Customer activity no longer offers payment creation. Backup access is under Settings.

Settings offers short editors for the business phone, email and logo, checkout tax template, default payment method and staff invitation. Each editor requests confirmation. Writes require settings access and use the standard Company, POS Profile or User save path. Checkout accepts an active template belonging to the shop company or a blank value for no tax. Payment selection is limited to the counter's configured methods. Invitations are limited to the four shop roles.

Verification on `bike_parts.skl`: migration succeeded and all 31 app integration tests passed in 12.909 seconds. This includes direct product creation with a retail price, stock draft creation, denied stock submission, payment-default editing, denied settings access and denied Cashier access to low-stock results. The earlier setup test assumed Cash always remained the default; it now checks exactly one default among the four seeded methods. The payment-edit test restores the previous selection. The changed JavaScript files passed syntax checks.

### Manual acceptance

1. Sign in with each role and compare the home tiles with the list above. Press Ctrl+K and Ctrl+G (Cmd on Mac); the Desk search should stay closed.
2. As Administrator, open **Settings → Business Profile**. Check the existing details, change a value, click **Save**, then decline the confirmation. Reopen and confirm the original value remains.
3. Open **Sales Tax Rates** and **Payment Methods**. Check the available choices and cancel without changing the business defaults. Open **Invite Staff** and verify the role choices before closing. Sending an invitation creates an account and emails the recipient.
4. As Shop Manager, open **Products → Add Product** on a development site. Save a test product with a retail price. Open **Stock → Count Stock**, enter the product, quantity and reason, then save the draft. A manager without the stock approver role should be unable to submit it.
5. Repeat the role checks in English and Bangla at desktop and mobile widths. Authenticated browser verification and a fresh-site install remain pending.

## M1 Item 1 · Shop wording

- Added English and Bangla wording for standard Desk labels shown in shop workflows. The built-in POS opening dialog uses **Open the Counter**, **Checkout Setup**, **Money at Opening**, **Payment Method** and **Starting Amount**. Customer activity uses **Unpaid Bills**.
- On `bike_parts.skl`, migration and `bench build` succeeded, and all 30 app integration tests passed in 7.913 seconds. The new Cashier test verified Desk translations for the opening dialog in both languages. A mocked run of the installed POS controller verified the title and all five field labels. JavaScript syntax and diff whitespace checks passed.
- Authenticated desktop and mobile browser review by role and a fresh-site installation remain unverified. Wording on unreviewed standard forms may still need adjustment. Item 2 awaits approval.

## Step 0 hand-edit verification · 23 December 2026

- Reviewed the wording lifecycle hooks and Supplier form/list hooks against the installed Frappe 16.67.1 source, and the primary Contact flow against ERPNext 16.63.0. Restored the required Supplier Name input that was dropped when Contact Person was added.
- On Bench `/home/shawon/office/my-bench`, `bench --site bike_parts.skl migrate` and `bench build` exited successfully. `bench --site bike_parts.skl run-tests --app bikeparts` passed all 29 integration tests in 9.336 seconds, including Manager registration, contact-person persistence, and denied Inventory Manager registration.
- A site translation lookup resolved Item to Product and Purchase Invoice to Supplier Bill. Both Supplier scripts passed the JavaScript syntax check. A mocked dialog run verified the required name, optional contact inputs, and registration payload. The diff whitespace check passed.
- Authenticated browser checks by role, language and viewport and a fresh-site installation remain unverified. Item 1 wording, including the POS opening dialog, awaits approval to start.

M0 rework audit for approval. Bench commands confirmed `/home/shawon/office/my-bench`, `bike_parts.skl`, bikeparts 0.0.1, Frappe 16.67.1 and ERPNext 16.63.0. The checkout started with an unstaged edit to `agent.md`. Current navigation source still uses Vendors and sends Stock to Item. No feature code or site data was changed during this audit. M1 and M2 require rework and new acceptance checks. The implementation notes and run results below describe the previous baseline only.

| # | Feature | Milestone | Status |
| --- | --- | --- | --- |
| 1 | Setup | M0 | Environment verified. App is installed, database responds, M0 found one Company and no POS Profiles. M1 added the first POS Profile and baseline account and payment mappings. |
| 2 | Architecture | M0 | Rework audit documented and awaiting approval. |
| 3 | UI and navigation | M1 | M1 shell implemented. Eight large tiles, role-filtered destinations and a restricted shop sidebar. Feature-specific screens and field simplification follow their milestones. |
| 4 | Dashboard | M6 | Metrics, stock alerts and recent transactions implemented. Manual Desk checks pending. |
| 5 | Inventory | M2 | Product registration, barcodes, base pricing, compatibility, photos, thresholds, stock counts, adjustments, damaged transfers and loss write-offs are ready for UI review. |
| 6 | Sales and POS | M4a | Counter changes and affected tests written. Migration, build, test execution and owner verification pending. |
| 7 | Sales returns | M4b | Implemented. Desk and fresh-site acceptance pending. |
| 8 | Purchases | M3 | Implemented and verified on the development site. Awaiting owner acceptance. |
| 9 | Customers | M2 | Customer registration, pricing groups, optional credit limits, activity links and a payment draft shortcut are ready for UI review. Payment posting and reconciliation continue in M5. |
| 10 | Suppliers | M2 | Pending configuration and views. Payments and reports continue in M5/M6. |
| 11 | Accounting | M5 | Account setup, opening entries, party payments, filtered cash and bank books, drawer closing and reconciliation with test transactions. |
| 12 | Expenses | M5 | Six-input expense entry, approval, voucher posting and reversal, category and date-range totals. |
| 13 | Reports | M6 | Standard and shop reports implemented. Automated output and permission checks passed. Manual layout and printer checks pending. |
| 14 | Settings | M1 | M1 baseline implemented. Shop Settings, locale/session defaults, native administrator shortcuts, counter profile, payment accounts and expense categories. Actual bank details and branding await client data. Receipt formats follow in M4 and restore rehearsal in M8. |
| 15 | Roles | M1 | M1 roles and server-side action permissions implemented. Four assignable Role Profiles use Frappe’s existing Administrator account for full administration. Operational voucher submit and cancel permissions and sensitive-action guards follow the owning milestones. |
| 16 | Printing | M4c | Receipt, A4 invoice and barcode labels implemented. Physical device validation pending. |
| 17 | Data migration | M7 | Pending Excel templates, fake-data rehearsal and validation. Real import pending client data. |
| 18 | Testing | M7 | Full test matrix pending. Milestone checks are planned alongside implementation. |
| 19 | Bug fixing and UAT | M7 | Pending release workflows, defect fixes, UAT checklist and owner sign-off. |
| 20 | Deployment | M8 | Pending deployment kit and restore rehearsal. Live deployment pending VM and domain. |
| 21 | Training and docs | M8 | Pending screenshot guides and handover. |

M0 checks performed were Bench version and site-app checks, read-only database queries, installed source inspection, the complete BRD review and public mockup page and asset review. M0 did not run transaction, browser, printing, performance, migration, backup or restore tests. M0 made no code or site configuration changes.

## M1 review

- The shop shell uses standard Desk routes. Cashier sees Sell, Return and Customers. Inventory Manager sees Buy and Stock. Accountant sees Money and Reports. Shop Manager sees the operational tiles and sales report. Administrator can open the full shop shell and settings.
- The existing company `stk` retains BDT and Sales Invoice POS mode. The baseline `Bike Parts Counter` uses Stores and a walk-in customer, cash by default, and separate bank, bKash and Nagad ledger accounts. VAT is off in this profile. Retail, wholesale and buying price lists are ready for item prices in M2. The defaults for shop users are dd-mm-yyyy, Asia/Dhaka, an eight-hour session expiry and password policy enabled.
- M1 adds the role profiles and permission rules without assigning staff accounts. Stock, Sales Invoice and accounting voucher submission remains disabled for the new roles while their workflow controls are pending. No GL or Stock Ledger entries were created.
- `bench --site bike_parts.skl migrate`, `bench build`, and the seven M1 Bench integration tests passed. The tests covered persisted setup, repeat initialization, translation, role-specific links, report and document access, and the real Desk boot payload. Chromium verified the Bangla Cashier tiles at mobile width, the return list and POS routes, denied Shop Settings access, and the System Manager Shop Settings form at desktop width. A separate fresh-site install remains unverified.
- Shop return thresholds are editable now. M4 will apply them to returns. Bank institution details, user assignments, print assets, and production backup and restore depend on their respective inputs and milestones.

### Review in Desk

1. Sign in as Administrator and open the **Bike Parts** app or `/desk/bike-shop`. All eight tiles should be visible.
2. In the page menu, open **Shop Settings**. Check company `stk`, profile **Bike Parts Counter**, BDT 5,000 and seven days. Open the profile and check its payment modes and stock settings. The page menu also links to **Download Backups**.
3. Assign the **Cashier** Role Profile to a development user. Sign in as that user and open Desk. Verify Sell, Return and Customers, and verify access to Shop Settings is denied. To see the Bangla labels, set the user's Language to বাংলা (Bangla) and reload Desk.
4. Use an **Inventory Manager** development user to open Buy and confirm it lands on Purchase Receipt. Use an **Accountant** development user to open Reports and confirm it lands on General Ledger.

## M2 first review — Product registration

The **Stock** tile opens the standard Item list. **Add Item** opens a short form for SKU, name, category, unit and optional brand. Items are registered as stock, sales and purchase items. The form starts at **Nos**, and registering an item leaves its initial quantity at zero. Creation uses the existing Item permissions.

1. Sign in as **Administrator** or **Inventory Manager** and open **Bike Shop → Stock → Add Item**.
2. Enter a new test SKU such as `TEST-PAD-001` and a name such as **Test Brake Pad**. Type **Products** in **Product Category** and press **Tab**. Keep **Nos** as the unit and leave **Brand** empty if there is no brand yet.
3. Click **Save Product**. Check that the Item list refreshes and shows your test product. Search by the SKU if the list has active filters.
4. Try the same SKU again. Expect a message asking for a different SKU and only one saved product.

The development-site migration, app asset build and 10 integration tests passed. The catalog tests include the Inventory Manager’s save, duplicate prevention, input validation and a Cashier’s denied direct create request. Chromium verified the Inventory Manager’s save, the Item list refresh, and the duplicate SKU message.

## M2 second review — Barcode registration

1. Sign in as **Administrator** or **Inventory Manager**. Open **Bike Shop → Stock** and select a saved product.
2. Click **Add Barcode**. Scan the product barcode or type a test code such as `001234567890`, then click **Save Barcode**.
3. Check the **Barcodes** table on the Item. The code should appear once and keep both leading zeroes.
4. Try adding the same code again to this product or to another product. Expect the duplicate message and one registered barcode.

The form uses standard ERPNext Item Barcode rows and Item write permissions. The 14 integration tests passed, including ERPNext scan lookup, blank and duplicate input, and Cashier permission checks. Chromium verified saving a barcode with leading zeroes, reloading the Item, and rejecting a duplicate. The development site’s cache was refreshed to load the Item form script.

## M2 third review — Product pricing

1. Sign in as **Administrator** or **Inventory Manager**. Open **Bike Shop → Stock** and open a saved test product.
2. Open the Item’s **Pricing** tab and click **Set Product Prices** above the price table. Enter **50.25** for buying, **85.50** for retail and **70** for wholesale, then click **Save Prices**.
3. Reopen the dialog to confirm the three rates are saved. Change retail to **90.25** and save again. Reopen to confirm buying and wholesale retained their values.
4. Check the table in the **Pricing** tab for the corresponding standard Item Price records. The editor uses the product’s stock unit and the three BDT lists set up in M1.

A blank field leaves that tier untouched. The editor handles general prices that are already effective and have no expiry. Party, batch, quantity and separately scheduled prices are managed through standard Item Price records.

The 18 integration tests passed, including updates, a zero rate, rejection of negative rates, permissions, and rollback when a price list is unavailable. Chromium verified that the Pricing tab shows the button at mobile width, and that users can save and reopen the three rates on desktop. Leaving wholesale blank kept its saved rate. This change uses the installed Item Price schema and Desk’s form script loader.

## M2 inventory review

1. Open **Bike Shop → Stock** as an Inventory Manager. The **Products** screen shows **Add Product**, **Low Stock**, **Count Stock**, and the damage and loss actions. Category, brand, unit and voucher lists are in the page menu.
2. Open a saved product. Use **Add Barcode** or **Set Minimum Stock** beside the product details. For compatibility, add the make and model in **Motorcycle Compatibility**. Upload a photo with **Image**. Open **Pricing** for the three shop prices.
3. Choose **Count Stock**, select a product, type the counted quantity and reason, then save the draft. Use the corresponding short form for damage and loss. A loss draft can issue from sellable or damaged stock.
4. Review the resulting ERPNext draft. A user with **Shop Stock Approver** can submit it. Compare the resulting quantity with **Low Stock** and the Item’s **Inventory** tab.

The mockup’s product list informed the visible product actions and smaller entry forms. Native voucher forms remain available for review, batches, valuation exceptions and multi-item adjustments.

Compatibility is stored on the Item and separate from the part’s brand. The app sync installed the new child table, stock types, warehouse, and approval role on the development site. ERPNext posts all stock and valuation changes through submitted vouchers. Browser checks, photo uploads and device testing remain for manual UI review. Vendors remain separate M2 work.


## M2 customer review

1. As a Cashier or Shop Manager, open **Bike Shop → Customers → Add Customer**. Enter a test name, choose Retail or Wholesale, and add a mobile number and email. Save and verify the customer and primary contact details.
2. As Administrator or Shop Manager, register a wholesale customer with a BDT 5,000 credit limit and confirm the Retail or Wholesale choice sets the standard customer group. Reopen the customer to confirm the company credit limit.
3. On a saved Customer, use **Sales History**, **Returns**, and **Unpaid Invoices**. The due amount sums positive outstanding amounts on submitted BDT sales invoices that the user can read.
4. With submitted sales test data and an Accountant or Administrator, open **Payment History** or **Customer Statement**. The statement opens the standard printable General Ledger scoped to the customer. **Receive Payment** opens a standard Payment Entry draft when there is an unpaid invoice. Payment posting and reconciliation are part of M5.

The 23 integration tests passed. Customer tests cover cashier registration with a linked Contact, admin wholesale and credit-limit setup, and denied registration for inventory-only users. The revised screens and a payment draft against a submitted invoice await browser review.


[Plan](plan.md) · [Requirement mapping](mapping.md) · [Owner decisions](open_questions.md)

### M2 follow-up, 23 December 2026

Supplier and customer invoice histories now open compact, paged dialogs. Count, damage and loss stay on the stock screen after saving a draft. Posting checks the shop warehouse, quantity and reason. Add Product includes the image reference and motorcycle rows in the product transaction. Frappe uploads the selected file separately before saving. Customer mobile search uses the existing list filter and standard POS Customer link search.

Migration and app build succeeded on bike_parts.skl. All 31 app tests passed, including supplier registration permissions, role navigation, stock posting, product image reference and compatibility, and customer mobile lookup. Desktop/mobile browser checks across roles and languages remain pending.

December 29 follow-up: Shop Settings now sets a cashier discount ceiling (default 0%). Counter submission checks line and bill discounts together and records approved exceptions.

Counter return approval now uses the total value of submitted returns against the original bill, including cash refunds and customer credit.

Dashboard sales and purchase totals and their invoice lists exclude opening invoices. Opening dues still contribute to customer and supplier balances.

The shop Reports menu includes ERPNext Balance Sheet for Accountant, with a Bangla label and a role grant for existing sites.

## M4a counter sales · 24 December 2026

Added counter closing permission for Cashier and Shop Manager (patch grant_counter_closing) and fixed a joined row in bn.csv. Migration, build, the counter, M1 and customer tests, and the closing and wholesale checks passed on bike_parts.skl. Fresh-site installation is pending. Cashier discounts are not yet capped.


