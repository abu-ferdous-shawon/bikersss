from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
	create_custom_fields({"Sales Invoice": [
		dict(fieldname="shop_return_reason", label="Return Reason", fieldtype="Small Text",
			insert_after="return_against", read_only=1, no_copy=1, depends_on="eval:doc.shop_return_reason"),
		dict(fieldname="shop_refund_method", label="Refund Method", fieldtype="Data",
			insert_after="shop_return_reason", read_only=1, no_copy=1, depends_on="eval:doc.shop_refund_method"),
	]})
