### Shop forms and record lists

Desk lists use task-specific default columns. Products show category and unit alongside the product name and SKU. Party lists show contact details. Bills show the posting date and total, plus outstanding amounts on sales and purchase invoices. Orders include the required-by date. Stock lists show warehouses or count differences, and cash sessions show staff and shift dates. Saved list layouts can override these defaults.

Trade forms hide optional shipping terms, contract text, print branding and repeat-document links. Product rows omit print page breaks and shipping weights. Sales forms also hide marketing attribution and sales commission fields. Payment, journal and stock forms omit optional print branding. These display settings use Property Setters. Stored values, accounting inputs, document links and standard print formats remain available to their existing consumers.

### M5 expense entry

Shop Expense has six staff inputs. Date defaults to today and Payment Method to Cash. Category selects a posting account below Shop Expenses. Amount is in BDT, Description explains the expense and Expense Receipt holds an optional attachment. The server resolves the company, cost center and payment account. The submitted form links to its accounting voucher.

### M4b counter returns

Return Goods shows the remaining quantity for each original bill row, quantity to return, damaged checkbox, refund method and reason. Cash is the default. Other reasons require details. The submitted Sales Invoice stores the reason and refund method as read-only fields. The server supplies the customer, original row link, price, warehouse and cash account.

| DocType | Field | Keep/hide | Reason | Default |
|---|---|---|---|---|
| Item | item_name, item_code, item_group, stock_uom, brand | Keep | Product identity | Products, Nos in Add Product |
| Item | barcodes, custom_motorcycle_compatibility, image | Keep | Scanning, fit, picture | none |
| Item | prices_html, stock_levels_html | Keep | Prices and quantity | none |
| Item | disabled | Keep | Archive without deleting | 0 |
| Item | All other fields | Hide | Not needed by shop features | Standard |
| Customer | customer_name, customer_group (Price Type) | Keep | Identity and price list | Retail in Add Customer |
| Customer | mobile_no, email_id | Keep | Contact | none |
| Customer | credit_limits | Keep | Credit; Manager changes only | none |
| Customer | disabled | Keep | Archive without deleting | 0 |
| Customer | customer_type | Hide | Mandatory, so defaulted | Individual |
| Customer | All other fields | Hide | Not needed by shop features | Standard |
### M1 Settings task dialogs

| Standard record | Field | Keep/hide in dialog | Reason | Default |
| --- | --- | --- | --- | --- |
| Company | phone_no, email, company_logo | Keep | Edit the shop's contact details and logo | Existing company values |
| Company | name | Hide | Settings already identifies the business | Shop Settings company |
| POS Profile | taxes_and_charges | Keep | Select a company sales tax template or clear it for future checkout | Current template |
| POS Payment Method | mode_of_payment, default | Keep | Pick one default among the counter's existing payment methods | Current default |
| User | first_name, email, role_profiles | Keep | Invite a staff member with a shop role | Select the role in the dialog |
| User | user_type, send_welcome_email | Hide | Create a Desk account and send the requested invitation | System User, enabled invitation |

### M3 purchases

| Record | Shop fields | Defaults and hidden fields |
| --- | --- | --- |
| Supplier order | Supplier, required-by date, products, quantities, rates and total | Shop company, BDT, shop buying list, counter store and today's required-by date. Rows inherit store and date. |
| Goods received | Supplier order, products, accepted quantities, units, rates and store | ERPNext copies order lines and proposes the remaining quantities. |
| Supplier bill | Receipt lines, supplier invoice number/date, amounts, tax and due date | ERPNext supplies company accounts and totals. Stock products require a receipt on ordinary bills and stock updating is blocked. |
| All three documents | Keep accounting, tax, batch, serial and return fields for native review | Hide shipping terms, shipping rule, free-form contractual terms and optional print branding. |
| Product prices | Latest receipt cost, read only, when available | Most recent submitted positive receipt line by posting date/time, then creation and line number. Base net rate divided by conversion factor gives BDT per stock unit before landed costs. |

### M4a counter sales

| Screen | Staff inputs | Defaults |
| --- | --- | --- |
| Sell | Customer, product search or scan, quantity, discount and optional sale price tier | Walk-in customer, Retail, customer-specific price list on selection, BDT and counter store. ERPNext supplies accounts, posting date and tax from the shop configuration. |
| Payment | Amount for each selected method | Counter payment methods and configured default. A registered customer can leave a balance due. |
| Recent Sales | Bill number, customer or status | Standard bill details and receipt preview. Drafts can be reopened. |
| Cancel Bill | Required reason and confirmation | Available to Administrator and staff with Shop Bill Canceller and bill access. |

The shop's POS Closing Entry uses the standard payment rows for opening, expected, counted and difference amounts. Enter physical cash in the Cash row's Closing Amount and confirm the count. Other drawer cash defaults to zero. Use a signed net amount and voucher references for cash that physically entered or left the drawer outside POS bills. A nonzero cash difference requires a reason. Saving recalculates the expected amounts and differences.
