# M4a code map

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
