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
