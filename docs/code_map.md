# M4 code map

The M4b return flow uses the following files.

| File | Responsibility |
| --- | --- |
| `bikeparts/returns.py`, `bikeparts/counter.py` | Build a credit note from the submitted sale, check permissions, quantities and approval limits, and guard direct submission. |
| `bikeparts/patches/install_returns.py`, `bikeparts/patches.txt`, `bikeparts/hooks.py` | Install the reason and refund method fields on existing and fresh sites. |
| `bikeparts/navigation.py`, `bikeparts/bikeparts/page/bike_shop/bike_shop.js` | Open submitted counter bills from the role-filtered Return tile. |
| `bikeparts/public/js/counter_bill.js`, `bikeparts/translations/bn.csv` | Show return quantities, condition, reason, refund preview and linked history in Desk. |
| `bikeparts/test_counter.py`, `bikeparts/test_m1.py` | Exercise refunds, damaged stock, stale submissions, manager approval and tile permissions. |
| `docs/field_map.md`, `docs/progress.md` | Record return fields and the manual acceptance check. |

| File | Responsibility |
| --- | --- |
| `bikeparts/counter.py` | Applies counter posting rules, checks item prices, records overrides and cancellations, and reads sales history with user permissions. |
| `bikeparts/hooks.py` | Connects invoice and customer events, page and form scripts, history requests, and fresh installation. |
| `bikeparts/setup.py` | Seeds the counter profile with discount and partial-payment support. |
| `bikeparts/patches/install_counter.py`, `bikeparts/patches.txt` | Installs counter permissions and updates existing profiles and customer price defaults. |
| `bikeparts/navigation.py` | Shows Sell to selling roles with page and submit access. |
| `bikeparts/public/js/counter.js` | Adds price-tier selection and product search focus to the standard POS. |
| `bikeparts/public/js/counter_bill.js` | Collects the cancellation reason and confirmation on a submitted counter bill. |
| `bikeparts/wording.py`, `bikeparts/translations/bn.csv` | Supplies English and Bangla counter wording. |
| `bikeparts/test_counter.py` | Exercises posting, history, permissions, split tender, walk-in credit blocking and cancellation. |
| `bikeparts/test_m1.py`, `bikeparts/test_customers.py` | Check updated navigation, profile permissions and customer price defaults. |
| `docs/field_map.md`, `docs/progress.md` | Record the counter fields and verification status. |
| `bikeparts/patches/grant_counter_closing.py` | Lets Cashier and Shop Manager submit the counter closing. |
