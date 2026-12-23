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
}

def apply():
    for source, target in WORDS.items():
        name = frappe.db.get_value("Translation", {
            "language": "en",
            "source_text": source,
            "context": ["is", "not set"],
        })
        doc = frappe.get_doc("Translation", name) if name else frappe.new_doc("Translation")
        doc.update({"language": "en", "source_text": source, "translated_text": target})
        doc.save(ignore_permissions=True)
    frappe.clear_cache()