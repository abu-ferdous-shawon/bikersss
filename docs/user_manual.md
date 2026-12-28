# Bike Shop user manual • M1–M6

Use this guide at an installed Bike Shop counter. The names in bold are English screen labels. Each path starts at **Bike Shop** unless a different starting point is given.

| I need to… | Go to |
| --- | --- |
| Sign in or give someone access | [First sign-in](#first-sign-in) · [Administrator setup](#administrator-setup) |
| Add parts, prices, people or opening balances | [Products and labels](#products-and-labels) · [Customers and suppliers](#customers-and-suppliers) · [Opening balances](#opening-balances) |
| Order, receive or adjust goods | [Buying and supplier returns](#buying-and-supplier-returns) · [Stock counts, damage and loss](#stock-counts-damage-and-loss) |
| Take a payment at the counter or refund a sale | [Selling](#selling) · [Customer returns and corrections](#customer-returns-and-corrections) |
| Pay bills, record costs or finish the shift | [Outstanding bills and money](#outstanding-bills-and-money) · [Expenses](#expenses) · [Close the drawer](#close-the-drawer) |
| Check performance or investigate a difference | [Dashboard and reports](#dashboard-and-reports) · [Practice walkthrough](#practice-walkthrough) |

## First sign-in

1. Ask your shop administrator for the shop website address and a staff invitation. Open the invitation sent to your email and follow its password setup link. Existing users can sign in with their own email and password at the shop website. Use the password reset link on the login page if needed.
2. Open **Bike Shop**. If you land elsewhere in Desk, open `/desk/bike-shop` on the same website. The recorded development site is `bike_parts.skl`. Your administrator supplies the address for your installation.
3. Find the tile for your task. Cashiers start at **Sell**, receiving staff at **Buy**, and accounts staff at **Customers**, **Suppliers**, **Expenses** or **Money**. See the [role and tile table](functionality.md#home-tiles-by-role) for the full list. If a needed tile is missing, give the administrator your login email and the tile name.
4. To work in Bangla, set your user’s **Language** to বাংলা (Bangla) in the user settings and reload Desk. An administrator can also edit your user through **Settings → Staff and security → Staff Accounts**. Return to Bike Shop home to change tasks. On a shared counter, sign out from the user menu when finished.

**Reading a form.** In a selection field, type part of the name or code and select the matching record. Check the company, date, unit and BDT amount before confirming. **Save Draft** keeps a transaction available for review. **Submit** posts the transaction. Keep the document number when handing work to another staff member. If the screen stops responding after submission, reopen the original document and check its status before entering it again.

## Administrator setup

1. Open **Settings**. Check the company, the **Bike Parts Counter** checkout profile and the return approval amount and days. The baseline uses BDT, a shop store, a walk-in customer and retail and wholesale price lists.
2. Choose **Business Profile**, enter the shop phone, email or logo, then **Save** and confirm. Under **Shop details**, maintain the address, letterhead, print layouts and document numbers as needed.
3. Choose **Sales Tax Rates**, select the active sales tax template for the company, save and confirm. A blank selection gives future counter sales no checkout tax. Choose **Payment Methods**, select the intended counter default and confirm. Under **Payments and tax**, review checkout setup, available methods, bank accounts and sales or purchase tax templates.
4. Choose **Invite Staff**. Enter name and email, choose Cashier, Inventory Manager, Accountant or Shop Manager, then save and confirm the invitation. Have the worker sign in and check the home tiles. For an authorized stock approver, rate approver or bill canceller, open **Staff Accounts**, select the user, assign the appropriate extra role listed in the [functionality reference](functionality.md) and save. Have the worker sign in again.
5. Under **Products and expenses**, maintain units, categories, brands and expense accounts. Under **Staff and security**, review staff access, language and security settings or open **Download Backups** to access available backup files. The development site’s last recorded check found password policy disabled. Review that setting during handover.

## Products and labels

1. As Inventory Manager or Shop Manager, open **Products → Add Product**. Enter a recognizable product name and unique SKU (your part code). Select a category and stock unit. **Nos** is the usual unit for individual pieces.
2. Enter a barcode if available, brand, buying price and retail/wholesale selling prices in BDT per stock unit. To help staff identify the part, attach its image and add one **Motorcycle Compatibility** row per make/model. **Brand** describes the part manufacturer. Enter **Minimum** for the shop’s low-stock warning.
3. Choose **Save Product**, find the SKU in Products and reopen it. A newly registered part starts with zero stock. Receive a delivery or record an approved opening count before selling it.
4. To change prices, open the saved product’s **Pricing → Set Product Prices**. Compare **Latest receipt cost per stock unit (BDT)** with the buying price. Enter the rates you want to change and choose **Save Prices**. Blank leaves a tier untouched. Reopen to verify. Use **Set Minimum Stock** on the product to change the alert threshold.
5. To register another barcode, save any pending product edits, select **Add Barcode**, scan or type the complete code including leading zeroes, and choose **Save Barcode**. A code must be unique across products. For packs, check the barcode row’s unit and the product’s unit conversion before using the label.
6. Open the saved product and choose **Print Barcode Labels**. Select the label printer and actual size (100%). The provisional label size is 70 × 35 mm. Compare SKU, digits and unit, then focus the product search on **Sell** and scan once into a practice cart. Check the product and sale unit and clear the cart.

## Customers and suppliers

- **Register a customer.** As Cashier or Shop Manager, choose **Customers → Add Customer**. Enter the name, choose **Retail** or **Wholesale**, enter mobile/email as available, then **Save Customer**. A Shop Manager or Administrator can also enter a BDT credit limit. Search by mobile when names are similar. Verify the contact and tier before using the customer for a credit sale.
- **Review a customer.** Open their record and choose **Sales History**, **Returns** or **Unpaid Bills**. Select a bill number to inspect it. Accounts staff can inspect **Payment History**. For a printable statement, open **Reports → Account History** (General Ledger), select the company, Customer party type, customer and dates, then print.
- **Register a supplier.** As Shop Manager or Administrator, choose **Suppliers → Add Supplier**. Enter the supplier name and any contact person, mobile and email, then **Save Supplier**. Open the saved supplier to check contact details. Inventory staff can select existing suppliers while receiving goods.
- **Review a supplier.** Open the supplier and choose **Purchases**, **Purchase Returns**, **Unpaid Bills** or, where available, **Payment History**. To produce a statement as Accountant, use the same Account History steps with Supplier party type.

## Buying and supplier returns

1. **Order.** As Shop Manager or Administrator, open **Buy → New supplier order**. Choose the supplier and **Required By** date. Add a row per product, quantity and buying price in BDT. **Save Draft**, review the order, then **Submit**. Give the order number to the receiver. Its list status becomes **Ordered**.
2. **Receive.** As Inventory Manager, open the submitted order and choose **Create → Goods Received**. Match the products, receiving store and units to the physical delivery. Enter only the quantities received this time. Save and submit the receipt. The order becomes **Partially Received** if units remain. Repeat from the same order for the next delivery until it reads **Received**. The receipt posts the stock movement.
3. **Bill.** As Shop Manager or Administrator, open the submitted receipt and create its **Supplier Bill**. Compare supplier, reference, quantity, price, taxes and total with the supplier’s invoice. Save and submit. Check the supplier’s **Unpaid Bills**. Billing from the receipt links the payable to goods already received. Leave stock updating to the receipt.
4. **Return a delivery.** Open the submitted Goods Received document and use its return action. Check the original receipt reference and limit the return rows to the units going back. Review the return quantities and store, save and submit. Check the outward movement in **Reports → Stock Ledger**.
5. **Record supplier credit.** If the supplier already billed those goods, have the manager open that submitted supplier bill and create its return/debit note for the credited lines and value. Submit and check the supplier balance and **Purchase Returns**. The goods return and supplier credit document answer separate questions: what left the store and how much the supplier credited.

## Stock counts, damage and loss

| Task on the Stock tile | What to enter | What submission does |
| --- | --- | --- |
| **Count Stock** | Product, actual counted quantity and reason. If the system says 8 and you counted 6, enter **6**. | Adjusts the shop store to the counted balance. |
| **Damaged Stock** | Product, number damaged and reason | Moves those units from sellable stock to Shop Damaged. |
| **Lost Stock** | Product, number missing and reason. Select **Take from Damaged Stock** if that was their location. | Issues units from the selected stock location. |

Choose **Save Draft** and note the document number in the message. Give it to the worker with **Shop Stock Approver** access. Open the matching Stock Count or Stock Change record (the product list menu provides voucher lists), check product, warehouse, date, quantity and reason, then submit. Check **Stock Ledger** for the movement and **Stock Balance** for the ending quantity. Use **Stock → Low Stock** to see which products need attention.

## Selling

1. Sign in as the cashier who will close this shift. Open **Sell**. If prompted to **Open the Counter**, choose the business and **Bike Parts Counter** checkout setup. Count the cash float, enter it as Cash **Starting Amount** under **Money at Opening**, check the other methods and confirm.
2. Use the walk-in customer for an anonymous paid sale. For customer history, wholesale pricing or an unpaid balance, select the saved customer first. Search for the product by name or SKU, tap its picture or scan the barcode into the search field. Check the cart after each scan.
3. Select a cart line to check the unit, quantity and rate. Change the quantity or remove an unwanted line. Use **menu → Choose Sale Prices** for retail or wholesale. Review the cart after changing tier. Enter an applicable discount and check the new total. A direct rate change requires price override authority and is recorded on the bill.
4. **Hold a sale.** Select **New Sale** and accept **Save this sale to finish later?** when prompted. To resume, open **Recent Sales**, choose **Draft**, find the customer or bill and select the draft’s edit action. Check its lines before checkout.
5. **Checkout.** Open the cart’s payment action and enter what was received under Cash, Bank Transfer, bKash or Nagad. For a BDT 500 split sale paid BDT 200 cash and BDT 300 bKash, check both rows and a zero remaining balance. For a credit sale, use the registered customer, enter only the payment actually received and check the amount left due. Submit once and retain the bill number.
6. **Print or reprint.** Open the submitted bill from the confirmation, sales history or **Return** list. Choose **Print → Counter Receipt** for an 80 mm roll at actual size or **Print → A4 Invoice** for full-page output. Check the printer, amount and payment split in preview. Reprint from that same bill number.

If stock validation stops checkout, confirm the SKU, sale unit, store and submitted receipt or stock count. If a credit sale is blocked, confirm the registered customer and have the manager review the credit limit and outstanding bills.

## Customer returns and corrections

1. As Cashier or Shop Manager, choose **Return**, find the original submitted counter bill and open **Return Goods**. Use the original number to distinguish two sales to the same customer.
2. Enter the number being returned against each original line. The displayed maximum accounts for previous returns. Check **Damaged Goods** on each affected line. Other returned stock goes back to sellable inventory.
3. Select **Cash** for an eligible paid refund or **Customer Credit** for a registered customer. Use customer credit for unpaid goods. Walk-in refunds use cash. Select **Wrong Part**, **Damaged Goods** or **Other** and enter details as prompted.
4. Choose **Review Refund**, compare the calculated amount and method with the goods, then confirm. If approval is required, give the manager the original bill number. The manager opens that bill and submits the return. At default settings a cashier can handle up to BDT 5,000 and up to seven days inclusive. Exceeding either limit requires the manager or Administrator.
5. Reopen the original and choose **Return History**. Open the linked credit note to verify quantities and refund, and print from it if required. After a stale-quantity message, reopen the return and use the refreshed remaining quantities.

**Cancel a mistaken sale.** An Administrator or designated **Shop Bill Canceller** opens the submitted original counter bill, chooses **Cancel Bill**, enters the cancellation reason and confirms reversal. Check the bill status and timeline. For a customer bringing back just part of a valid sale, use **Return Goods** so the retained items stay on the original bill.

## Opening balances

Administrator performs this once per agreed opening position. Assemble the dated cash/bank balances and the list of outstanding customer and supplier invoices. Check existing opening vouchers first to prevent duplicate balances.

1. Open the standard **Journal Entry** list (shop wording **Account Entry**, Desk path `/desk/journal-entry`) and create an **Opening Entry**. Select the shop company and agreed posting date. For positive cash and bank balances debit each corresponding account and credit **Temporary Opening** for the total. Save and submit the balanced entry. Filter Account History by voucher number to verify both sides.
2. Open **Opening Invoice Creation Tool** at `/desk/opening-invoice-creation-tool`. Choose company and **Sales**, enter one row per outstanding invoice with customer, reference, dates and remaining amount, then **Create Invoices**. Repeat with **Purchase** for suppliers.
3. Match each party’s **Unpaid Bills** to the source list, and the cashbook and bankbook to the opening records. Have the accountant reconcile Temporary Opening against the full opening position.

## Outstanding bills and money

1. As Accountant, open **Customers → customer → Unpaid Bills** for a collection or **Suppliers → supplier → Unpaid Bills** for a payout. Select the relevant bill’s **Receive Payment** or **Pay Supplier** action.
2. In the payment draft, verify the party, direction, date, payment method and cash/bank account. Enter the actual amount and allocate it to the referenced bill. Enter the transfer reference and date for a bank payment. Save and submit.
3. Check **Payment History** and reopen **Unpaid Bills**. A BDT 100 payment allocated to a BDT 300 invoice leaves BDT 200 outstanding. After the balance is settled it drops from the unpaid list.
4. Open **Money → Cashbook** for the cash account or **Bankbook** for the specific bank or wallet account. The ledger initially covers one month ago through today. Adjust the dates, find the voucher and compare the debit or credit to the payment. Check the specific bKash or Nagad account for a wallet transfer.

## Expenses

1. As Accountant, open **Expenses → New**. Enter date, category, positive BDT amount, payment method and description. Attach the receipt if available. Save the draft and give its number to the Shop Manager.
2. The manager opens the draft, checks the category, receipt, amount and method and chooses **Submit**. Open the linked Journal Entry to see the expense and the payment account. Administrator can cancel an incorrect submitted expense and verify the reversal.
3. Open **Expenses → Shop Expense Totals** or use **Reports**. Set identical start and end dates for a single day or the first and last dates of the desired period. Check the category total against posted vouchers. A missing category can be added by Administrator through **Settings → Products and expenses → Accounts and Expense Categories**, as a posting account directly under the company’s **Shop Expenses** group.

## Close the drawer

1. The cashier who opened the shift chooses **Sell → menu → Close the POS**. Confirm the opening record and review the shift’s bills and payment rows. Count the physical cash and enter it in **Cash → Closing Amount**.
2. In **Other drawer cash**, enter the net of separate cash receipts and payouts that physically used this drawer. List their posted voucher references. For a BDT 50 expense paid from the drawer, enter **−50**. Counter bill payments and refunds are already included. A bank or wallet payment contributes nothing to the physical cash count.
3. Save and compare **Expected Amount** with the count. For an opening float of 1,000, cash sales of 400, a cash refund of 100 and that separate payout of 50, expected cash is **BDT 1,250**. A count of 1,248 gives a **BDT 2 shortage**.
4. Recount, correct entry errors, explain any remaining difference, confirm the count and submit. Keep the closing voucher number. The closing records the variance. The accountant handles any required adjustment on a separate voucher.

## Dashboard and reports

Open **Dashboard** as Shop Manager, Accountant or Administrator. Choose **Today**, **Month** or **Year**. Select an amount to inspect the records behind it. Net sales and purchases reflect submitted bills less returns. Gross profit compares selling amount with cost. Expenses open category totals. Closing stock value, receivables, payables and cash/bank balances are ending figures. All three periods end today, so changing period can change movement totals while leaving ending balances identical.

Stock alerts show the shop warehouse at the displayed time. **Low Stock** means positive quantity at or below minimum. **Out of stock** means zero or below. **Recent transactions** shows up to ten submitted vouchers visible to you for the period. Select a voucher number to inspect it. An accountant-only dashboard omits stock alerts. Cash and bank drill-downs follow Money access.

| What to check under Reports | Report to open and how to use it |
| --- | --- |
| Sales and cashier activity | **Sales History** (Sales Register) for bills, **Item-wise Sales Register** for products, **POS Register** for cashier grouping. Set dates and inspect the relevant bill. |
| Purchases | **Purchase Register** for supplier invoices, **Item-wise Purchase Register** for product detail. Select the period in which the bill posted. |
| Party balances | **Customer Ledger Summary** or **Supplier Ledger Summary** for movement and balances. Use **Accounts Receivable** or **Accounts Payable** for outstanding bills at a date. |
| Margins | **Gross Profit** opens grouped by item code with returned invoices included. Review sales and buying cost for the same period. |
| Inventory | **Stock Balance** for quantity and value by item/store. **Stock Ledger** for dated movements and voucher references. **Shop Stock Alerts** for current shortages, searchable by product or SKU. |
| Finance | **Account History** (General Ledger) for postings and account balances. **Profit and Loss Statement** for income and expenses over a period. |
| Refunds and expenses | **Shop Return Summary** separates cash refunds and customer credit. Set dates and search by original bill or return number. **Shop Expense Totals** groups submitted spending by category. |
| Who changed a transaction | **Shop Transaction Audit** lets a Shop Manager or Administrator filter by date and search by user, voucher or reason. Open a linked document to inspect recorded changes, cancellations or exceptional return approvals. |

Inventory Managers get the inventory reports. Shop Managers get the business and stock reports. Accountants also get the finance reports. The audit and other shop-specific reports have their own permissions. For a copy, apply the filters first, then choose **Export → Excel** or **Print → PDF** when available. Compare the exported date range and total with the screen. For an unexpected total, check company, dates, store or account, document status and any return against the original transaction.

## Practice walkthrough

On a practice site, have a manager create a test product priced at BDT 100 retail, order four pieces and have inventory staff receive them. Check **Stock Balance** for four. Open a cashier shift with BDT 500 cash, sell two pieces for BDT 200 cash, then return one as damaged for a BDT 100 cash refund. Check the original bill’s **Return History**, two remaining sellable pieces and one damaged piece. With no other drawer movements the cashier should count **BDT 600**. Have the accountant match the cash refund in **Shop Return Summary** and the manager inspect the stock movements in **Stock Ledger**. These example figures assume no tax or discount.

This edition describes the implementation through M6. Physical device output and the final role-by-role English/Bangla screen walkthrough still require local acceptance. The [functionality reference](functionality.md#verification-and-handover-status) records the latest verification status.
