import frappe

WORDS = {
    "Item": "Product",
    "Items": "Products",
    "Item Code": "Product Code",
    "Item Name": "Product Name",
    "Item Group": "Category",
    "Sales Invoice": "Bill",
    "POS Invoice": "Counter Bill",
    "Purchase Receipt": "Goods Received",
    "Purchase Invoice": "Supplier Bill",
    "Stock Reconciliation": "Stock Count",
    "Stock Entry": "Stock Change",
    "Warehouse": "Store",
    "Payment Entry": "Payment",
    "Journal Entry": "Account Entry",
    "Point of Sale": "Sell",
    "Create POS Opening Entry": "Open the Counter",
    "Opening Balance Details": "Money at Opening",
    "Opening Amount": "Starting Amount",
    "Mode of Payment": "Payment Method",
    "Company": "Business",
    "POS Profile": "Checkout Setup",
    "Please add Mode of payments and opening balance details.": "Choose a payment method and enter the starting amount.",
    "POS Opening Entry": "Counter Opening",
    "POS Closing Entry": "Counter Closing",
    "Purchase Order": "Supplier Order",
    "Sales Register": "Sales History",
    "New Invoice": "New Sale",
    "Recent Orders": "Recent Sales",
    "Hide Recent Orders": "Hide Recent Sales",
    "You have unsaved changes. Do you want to save the invoice?": "Save this sale to finish later?",
    "Search by item code, serial number or barcode": "Search by product name, SKU or barcode",
    "General Ledger": "Account History",
    "Supplier Group": "Supplier Category",
}

def apply():
    for source, target in WORDS.items():
        name = frappe.db.get_value("Translation", {
            "language": "en",
            "source_text": source,
            "context": ["is", "not set"],
        })
        doc = frappe.get_doc("Translation", name) if name else frappe.new_doc("Translation")
        if doc.is_new() or doc.translated_text != target:
            doc.update({"language": "en", "source_text": source, "translated_text": target})
            doc.save(ignore_permissions=True)
    frappe.clear_cache()
