# Open questions for the shop owner

These are proposed defaults from the build instructions and decisions from BRD §14 and the purchase requirements.

| Topic | Planning default | Owner decision |
| --- | --- | --- |
| VAT and pricing | VAT available and off. BDT. | Confirm whether VAT applies, the rate and registration details, and whether displayed prices include VAT when enabled. |
| Language and formats | English and Bangla available per user, with BDT and dd-mm-yyyy. | Confirm the default language and shop terms to use in the translation. |
| Printing and scanning | 80 mm thermal receipt, A4 invoice and barcode labels. | Confirm printer and scanner models, label size and whether 58 mm is also needed. |
| Mobile financial services | Record bKash and Nagad manually. | Confirm merchant accounts and reconciliation procedure. |
| Return approvals | Manager approval above BDT 5,000 or older than seven days. Both thresholds configurable. | Confirm amount and age, how age is counted, acceptable reasons and damaged-goods disposition. |
| Credit and discounts | Credit sales for registered customers only. Credit limit is optional per customer. Wholesale for wholesale customers or when selected at checkout. | Confirm limits, default terms and which roles may switch price lists or override prices and discounts. |
| Accounting and close | Standard double-entry with Balance Sheet. Expected versus counted cash at day end. | Confirm accounts, fiscal year and how shared drawer collections, expenses and cash transfers should feed closing. |
| Negative stock | Off unless the Administrator enables it under the supported ERPNext limits. | Confirm the operational exception policy. |
| Users and branches | One shop and about five users. Capture company, warehouse and cost center so future branches can be added. | Confirm initial users, assigned roles and concurrent tills. |
| Hosting and interruptions | Online-only cloud VM. | Confirm VM, domain, operator, backup retention and staff procedure during internet or power loss. |
| Migration | Excel templates and clearly fake rehearsal data. | Provide sample catalog, customer and vendor data, opening stock, balances and outstanding invoices. Confirm opening cutover date and sign-off owner. |
| Warranty | No warranty handling at launch. | Confirm the desired receipt wording and how warranty inquiries are handled today. |
| Purchase cost | Use standard receipts and valuation. ERPNext last purchase rate can also update when a PO or purchase invoice is submitted. | Confirm whether the displayed cost means last receipt rate, a buying list price or inventory valuation. Confirm timing, currency, UOM, landed cost and returns treatment. |
| Reporting | Submitted and permission-scoped records. Today, month and year in the site time zone. | Confirm tax inclusion, refund presentation and report date ranges. Agree on sample catalog size and test device for the POS search target. |
