  Business Requirements Document
 Bike Parts & Accessories Shop
 Management Solution

 A centralized system for sales, purchase, inventory, accounting,
 expenses, customers and vendors of a motorcycle parts and
 accessories shop.





   VERSION                                     DATE
   1.2 (Refined Draft)                         8 December 2026




   STATUS                                      PREPARED BY
   For Development Team Review                 Starkology Solution Limited



















































Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited              Page 1 / 11

1. Project Overview


The proposed solution is a centralized business management system for motorcycle spare parts
and accessories shops. It manages daily operations: sales, purchase, inventory, accounting,
expenses, and customer and vendor management.

The primary focus is a simple, fast, user-friendly system that people of different ages and
technical skill levels can operate with minimal training.


2. Project Objectives


   Simplify daily shop operations.
   Manage all business activities from a centralized platform.
   Enable instant sales and sales returns with minimum clicks.
   Maintain accurate inventory and financial records.
   Manage wholesale vendors and retail customers.
   Provide comprehensive business reports.


3. Scope


In scope
   Dashboard, Sales & POS, Sales Return
   Purchase, Inventory, Customers, Vendors
   Accounting, Expenses, Reports
   User roles, permissions and audit trail
   Settings & administration, data migration, backup

The system is designed so that multiple branches can be supported in future.


4. Functional Modules & Requirements


4.1 Dashboard

Purpose: Provide an overview of the entire business.

Key features
   Today's total sales and purchase.
   Monthly sales overview.
   Total expenses.
   Gross profit overview.









Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                     Page 2 / 11

   Cash and bank balance.
   Total customer dues.
   Total vendor payables.
   Current stock value.
   Low-stock and out-of-stock alerts.
   Recent transactions.
   Date-range switch (today / this month / this year).

4.2 Sales & POS Management

Purpose: Manage fast and efficient counter sales.

Key features
   Quick product search by name, SKU or barcode.
   Add products to cart; automatic price and quantity calculation.
   Retail and wholesale pricing.
   Discount management.
   Multiple payment methods: cash, bank and mobile financial service (bKash, Nagad, etc.).
   Instant invoice generation and receipt printing.
   Customer selection or walk-in sales.
   Sales history and transaction details.
   Hold / resume a sale (for a customer who is still choosing).
   Split payment (part cash, part mobile banking) and credit (due) sales for registered customers.
   Invoice reprint and invoice cancellation with reason (permission-controlled).
   Warning when selling an out-of-stock product.


   Key requirement: A cashier must complete a regular sales transaction with minimum clicks
   and without unnecessary screens.


4.3 Sales Return Management

Key features
   Search original sales invoice.
   Full and partial product returns.
   Automatic refund calculation.
   Cash refund or customer credit.
   Automatic stock adjustment.
   Return reason selection.
   Return history.
   Approval for exceptional returns.
   Option to mark returned goods as damaged (not restocked).














Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                         Page 3 / 11

4.4 Purchase Management

Purpose: Manage product procurement from wholesale vendors.

Key features
   Purchase order creation and vendor selection.
   Product and quantity selection; purchase price management.
   Goods receiving: partial and complete.
   Purchase invoice management.
   Purchase return.
   Vendor payment tracking and purchase history.
   Automatic update of product cost price on receiving (rule to be confirmed).
   Purchase order status: Draft, Ordered, Partially Received, Received, Cancelled.

4.5 Inventory Management

Key features
   Product creation and management; categories and brands.
   SKU and barcode management.
   Purchase price, retail and wholesale selling price.
   Available stock quantity, stock adjustment, stock movement history.
   Low-stock and out-of-stock alerts.
   Stock valuation and product-wise stock reports.
   Minimum stock level per product (drives the low-stock alert).
   Physical stock count (stock take) with variance adjustment.
   Damaged / lost stock write-off with reason.
   Barcode label printing and bulk product import from Excel.
   Product image (optional).

Product information
   Product name, brand, category
   SKU, barcode
   Compatible motorcycle brand/model
   Purchase price, selling price, wholesale price
   Current stock
   Unit of measure (pcs, litre, set) and minimum stock level

4.6 Customer Management

Key features
   Customer registration and contact information.
   Purchase history and sales return history.
   Outstanding balance tracking and payment history.
   Customer-wise transaction reports.









Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                      Page 4 / 11

   Customer type: Retail or Wholesale (sets the default price type).
   Receive due payment against outstanding balance; printable customer statement.

4.7 Wholesale Vendor Management

Key features
   Vendor registration and contact information.
   Vendor-wise purchase history.
   Vendor payment tracking and outstanding payable balance.
   Purchase return history.
   Vendor ledger and vendor transaction reports.
   Printable vendor statement.

4.8 Accounting Management

Key features
   Cash and bank account management.
   Customer receivables and vendor payables.
   Income tracking; payment and receipt management.
   Cashbook and bankbook.
   General ledger.
   Profit & Loss statement.
   Balance Sheet (if full accounting is implemented).
   Financial transaction history.
   Opening balances for cash, bank, customers and vendors.
   Day-end cash closing (expected vs counted cash).

4.9 Expense Management

Key features
   Expense entry with category, date, amount, payment method and description.
   Supporting document attachment.
   Expense approval (if required).
   Expense category management.
   Daily, monthly and yearly expense reports.

Example categories
   Shop Rent, Electricity Bill, Internet Bill
   Employee Salary, Transportation, Maintenance, Other Expenses

4.10 Reporting & Analytics

All modules must have their respective reports.












Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                    Page 5 / 11

  Module                       Required reports

  Dashboard                    Daily, monthly and yearly business overview

  Sales                        Sales summary, product-wise, cashier-wise

  Sales Return                 Return history and refund summary

  Purchase                     Vendor-wise and product-wise purchase

  Inventory                    Stock balance, stock movement, low stock

  Customers                    Customer ledger and outstanding dues

  Vendors                      Vendor ledger and outstanding payables

  Accounting                   Cashbook, bankbook, ledger, P&L

  Expenses                     Category-wise and period-wise expenses

  Profit                       Product-wise and period-wise gross profit

  Audit                        User activity and changed-transaction log

Reports must support date filters, search, print and Excel/PDF export where applicable.

4.11 Settings & Administration

Purpose: Configure the system without developer help.

Key features
   Business profile: shop name, address, phone, logo.
   Invoice and receipt template; invoice numbering format.
   Tax / VAT setting (on or off; rate).
   Payment methods and bank account setup.
   Units, categories, brands and expense categories.
   User management and password reset.
   Backup and restore.


5. User Roles & Access Management



  User role                   Access

  Administrator               Full system access, including settings, users, backup and audit trail

  Shop Manager                Sales, purchase, inventory, customers, vendors and reports

  Cashier                     POS, sales, customer and sales return (as permitted)












Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                         Page 6 / 11

  User role                   Access

  Inventory Manager           Products, purchase receiving and stock

  Accountant                  Accounting, expenses and financial reports

Access must be configurable per user, by module and by action (view, create, edit, delete,
approve, print/export). Sensitive actions (invoice cancellation, price override, stock adjustment,
exceptional return) require explicit permission and are recorded in the audit trail.


6. Business Rules


Proposed defaults. Each rule must be confirmed with the shop owner.

   An invoice, once finalized, cannot be edited; corrections are made through return or
   cancellation with a reason.
   Stock cannot go below zero unless the Administrator enables negative stock.
   Every sale, return and purchase receiving creates a stock movement record.
   Wholesale price applies when the customer type is Wholesale or when selected at checkout.
   Credit (due) sales are allowed only for registered customers; an optional credit limit can be set
   per customer.
   Returns above an owner-defined amount or age need manager approval.
   Deleted records are archived, not erased, so history and reports stay consistent.


7. Business Workflow



  Purchase to Inventory                                       Sales to Accounting

   1. Vendor Selection                                         1. Product Selection
   2. Purchase Order / Purchase Entry                          2. POS Checkout
   3. Goods Receiving                                          3. Payment Collection
   4. Inventory Update                                         4. Invoice Generation
   5. Vendor Payable / Payment Update                          5. Stock & Accounting Update


8. General UI/UX Requirements


This is one of the most important requirements of the project.

   Simple and clean interface; easy navigation between modules.
   Large and readable buttons; clear icons and labels.
   Minimal data entry; quick product search; minimum clicks for regular sales.
   Responsive design for different screen sizes.










Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                         Page 7 / 11

   Clear success and error messages; consistent layout throughout.
   Keyboard shortcuts and barcode-scanner friendly POS (search field always focused).
   Confirmation before destructive actions.

   Primary objective: Even a person with limited computer experience should be able to
   operate basic sales, purchase and inventory functions with minimal training.

A clickable UI mockup (Bike_Shop_UI_Mockup) accompanies this document as the visual
reference.


9. Non-Functional Requirements



  Area               Requirement

  Performance        Fast response for regular POS and inventory operations. Proposed target: product
                     search results in under 1 second.

  Security           Secure login and role-based permissions. Password policy, automatic session timeout,
                     encrypted password storage.

  Data               Accurate stock and financial transactions; no partial saves (transactions are all-or-
  integrity          nothing).

  Backup             Regular database backup and recovery. Daily automatic backup; restore tested before
                     go-live.

  Scalability        Future support for multiple branches and users.

  Compatibility      Modern desktop browsers and responsive layout for tablet and mobile screens.

  Audit trail        Track important transaction changes and user activities (who, what, when).

  Usability          Interface language to be confirmed (English / Bangla); Bangladeshi Taka (BDT)
                     formatting and local date format.

  Availability       Behavior during internet or power interruption to be confirmed (see Open Questions).


10. Data, Hardware & Integrations



  Topic                       Requirement

  Data migration              Import existing products, customers, vendors, opening stock and opening
                              balances from Excel templates.

  Hardware                    Barcode scanner, receipt printer (thermal) and A4 printing; confirm models in
                              use.












Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                              Page 8 / 11

  Topic                      Requirement

  Mobile financial           Phase 1: record the payment method manually. API integration only if the client
  services                   requests it.

  Notifications              Optional SMS for payment-due reminders; not required for first release.

  Exports                    Excel and PDF for all reports; printable invoices and statements.


11. Assumptions & Constraints


   Single shop (one branch) at launch, with a small number of simultaneous users.
   Currency is BDT; all prices include or exclude tax according to the Settings.
   The shop owner will provide product data and opening balances before go-live.
   Hosting and internet availability will be confirmed before development starts.


12. Development Priority



  Phase                         Modules

  Phase 1 – Core                Dashboard, Sales & POS, Sales Return, Purchase, Inventory, Customers,
                                Vendors. Login, basic roles and settings.

  Phase 2 – Business            Accounting, Expenses, Reporting, full User Management, audit trail, backup
  Operations


13. Expected Project Outcome


The final solution should let the shop owner:

   Monitor the complete business from one dashboard.
   Sell spare parts quickly and process returns easily.
   Manage wholesale purchases and vendors.
   Monitor real-time stock.
   Track all income and expenses.
   View comprehensive business reports.



























Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                          Page 9 / 11

14. Open Questions for the Client



  #     Question                                                                         Impact

  1     Is VAT / tax charged on invoices?                                                Invoice, reports

  2     Interface language: English only or Bangla too?                                  All screens

  3     Receipt size: 58 mm, 80 mm thermal or A4?                                        Print design

  4     Mobile payments: record only, or integrate bKash/Nagad API?                      Scope, cost

  5     Return approval limits (amount and days)?                                        Return rules

  6     Are credit sales allowed? Any credit limit?                                      Customers, accounting

  7     Simple cash-based accounting or full double-entry with Balance                   Accounting design
        Sheet?

  8     Is negative stock ever allowed?                                                  Inventory rules

  9     Number of users and shops at launch?                                             Licensing,
                                                                                         performance

  10    Cloud or local-server hosting? Must it work offline?                             Architecture

  11    Existing data to migrate (Excel, other software)?                                Data migration

  12    Is there warranty on parts or accessories?                                       Returns, inventory


15. Development Team Review & Approval


Before development starts, the team should review:

   All module requirements and business rules.
   Business workflows.
   Database structure and relationships.
   UI/UX wireframes and the clickable mockup.
   User roles and permissions.
   Accounting and inventory logic.
   MVP scope and development estimation.
   Answers to the open questions in section 14.


  Role                                          Name                 Signature                     Date

  Client / Owner

  Project Manager










Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                        Page 10 / 11

  Role                                           Name                  Signature                     Date

  Lead Developer


Appendix A — Glossary



  Term                                   Meaning

  SKU                                    Stock Keeping Unit: unique product code

  POS                                    Point of Sale: the counter sales screen

  Receivable / Payable                   Money owed by customers / owed to vendors

  Stock take                             Physical count compared with system stock

  MFS                                    Mobile financial service (bKash, Nagad, etc.)





















































































Bike Parts & Accessories Shop BRD v1.2 · Starkology Solution Limited                                           Page 11 / 11
