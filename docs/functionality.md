# Bike Parts & Accessories Shop • Functionality through M6

The shop runs inside Frappe/ERPNext v16 Desk. Staff use one company’s BDT counter, stock records and accounts. A submitted sale connects the customer, payments, products and store movements to one bill. The original document number lets another worker trace a return, settlement or report figure back to that transaction. For the operating steps, use the [shop user manual](user_manual.md).

## What each milestone delivers

| Milestone | What staff can do | Where the result appears |
| --- | --- | --- |
| M1 • Shop setup and access | Sign in to role-specific Desk tiles in English or Bangla. Configure the business profile, staff access, checkout defaults, tax template and return approval limits. | Bike Shop home, Shop Settings, company and counter profile |
| M2 • Catalog and parties | Register products with a unique SKU, barcodes, unit, image, brand, bike compatibility, minimum stock and buying, retail and wholesale prices. Maintain customer tiers, contact details, credit limits and supplier contacts. Inspect bill and payment activity. | Products, Customers and Suppliers |
| M2 • Stock control | Identify shortages, record a physical count, move damaged goods out of sellable stock and record lost units. Staff prepare reasoned drafts and an authorized approver posts the adjustment. | Stock Count or Stock Change, warehouse quantities and Stock Ledger |
| M3 • Purchasing | Order goods, receive in stages, bill delivered stock, return goods to a supplier and record supplier credit. Compare the latest eligible receipt cost per stock unit with the maintained buying price. | Supplier order status, linked receipts, supplier bills and debit notes |
| M4 • Counter sales | Open a shift, scan or search products, use retail or wholesale rates, discount, hold and resume sales, take split payments or sell on credit to a registered customer. Authorized staff can override a rate or cancel with a reason. | Submitted stock-updating bill, payment split, outstanding balance and bill timeline |
| M4 • Returns and printing | Return all or part of a bill, separate damaged goods, calculate a cash refund or customer credit, enforce value and age approvals and inspect linked returns. Print or reprint an 80 mm receipt, A4 invoice or product barcode labels. | Original bill, linked credit note, stock and payment records |
| M5 • Money and closing | Enter opening balances and outstanding bills, collect customer dues, settle suppliers, review cash and bank books and reconcile a cashier’s physical drawer. Cash, Bank Transfer, bKash and Nagad have separate payment mappings. | Opening vouchers, allocated payments, account history and counter closing |
| M5 • Expenses | Prepare a categorized expense with a receipt, approve it, inspect its accounting entry, reverse an incorrect posting and total spending by category. | Shop Expense, linked journal and Shop Expense Totals |
| M6 • Management information | Review period sales, purchases, gross profit and expenses, ending balances, current stock alerts and recent transactions. Drill into permitted records, filter reports and print or export results. | Dashboard, fourteen standard report choices across roles and four shop reports |

## Home tiles by role

| Sign-in role | Home tiles with baseline access |
| --- | --- |
| Cashier | Sell, Return, Customers |
| Inventory Manager | Products, Stock, Buy, Reports |
| Shop Manager | Sell, Return, Products, Stock, Buy, Customers, Suppliers, Expenses, Dashboard, Reports |
| Accountant | Customers, Suppliers, Money, Expenses, Dashboard, Reports |
| Administrator | All of the above plus Settings |

Desk checks both the role and the permission to open each destination. A tile can lead to different actions for two workers. Inventory staff receive orders, while the Shop Manager orders and bills. Accountants can read party records and settle bills. Shop Managers can approve expense drafts. **Shop Stock Approver**, **Shop Price Override** and **Shop Bill Canceller** are additional permissions for specific actions. The return value and age exception goes to a Shop Manager or Administrator.

## Reading the records

Orders describe commitments. Receipts record delivered quantities. Supplier bills establish the amount payable. A customer bill records a sale and updates counter stock. A credit note links a refund to the original bill. A payment records money received or paid and its allocation to outstanding bills. A drawer closing records the count and variance. These separate documents let staff reconcile goods, money and outstanding balances independently.

## Verification and handover status

The latest recorded M6 run on the development site passed 49 of 50 integration tests. The password-policy check found the site setting disabled. Recorded checks include report permissions and Excel/PDF output. Fresh-site installation, physical printer/scanner acceptance and final English/Bangla desktop and mobile walkthroughs remain open. Migration rehearsal, deployment and release sign-off belong to later milestones. See the [dated implementation and verification notes](progress.md).
