# Desk screens by role

The shared Bike Shop home renders the server-approved tiles below. Permissions also apply to direct routes and requests. Combined roles receive the union of their eligible screens. Settings is for Administrator at these gates. Shop Stock Approver adds approval to the Stock screen for an authorized stock user. It does not require a separate home.

| Role | M1 acceptance target | M2 acceptance target |
| --- | --- | --- |
| Administrator | Settings | Settings, Products, Stock, Customers, Suppliers |
| Shop Manager | Shop home with a clear empty state | Products, Stock, Customers, Suppliers |
| Cashier | Shop home with a clear empty state | Customers |
| Inventory Manager | Shop home with a clear empty state | Products, Stock |
| Accountant | Shop home with a clear empty state | Customers and Suppliers, read only |

An M1 tile can remain visible for an existing feature only if it already meets its usability and permission acceptance checks. Sell, Return, Buy, Money, Expenses and Reports stay hidden until their workflows are ready. Buying and selling records may appear as read-only party history, subject to permission.

| Tile | First level | Second level |
| --- | --- | --- |
| Settings | Shop setup with plain labels and links grouped by task | One editor for business details, receipt setup, tax, payment methods, bank details, product lists, expense categories or staff access. Backup and restore actions require explicit authorization. |
| Products | Search by product name, SKU or barcode. Show photo, name, SKU and on-hand quantity, with Add Product as the main action. | Add or edit Product using the ten requested inputs plus compatibility and image. Save Product once. |
| Stock | Four labelled actions, Low Stock, Count Stock, Damaged Stock, Lost Stock. Include recent movements and pending approvals within this screen. | Low Stock shows product, on hand and minimum including zero stock. Count takes product, actual quantity and reason. Damage takes product, quantity and reason. Loss also asks where the stock came from. A saved draft can be reviewed and approved within its screen by an authorized user. |
| Customers | Search by name or phone. Add Customer for permitted roles. | Name, Retail/Wholesale, phone, email, optional authorized credit limit. Saved customer shows permission-scoped sales, returns, unpaid invoices and historical payments within the same level. |
| Suppliers | Search by name or phone. Add Supplier for permitted roles. | Name, contact name, phone and email. Show submitted purchases, returns, unpaid bills and historical payments within the same level, as permitted. |

Every traversable screen needs a way back to its tile or list. Keep one primary action for the current task, plain error recovery, large touch targets, and confirmations for destructive actions. Check the entire route in both languages at desktop and mobile widths, including empty results, denied actions and read-only views.

### M3 Buy

Administrator and Shop Manager can order, receive, bill and return products. Inventory Manager opens orders to receive or return goods. Cashier and Accountant have no Buy tile. Buy opens supplier orders with receiving progress. Goods Received and Supplier Bill lists are available to users with read access. Open an order and choose Create → Goods Received. From submitted goods, create a supplier bill or a purchase return. From the submitted bill, create a debit note for the supplier credit.
