from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

from bikeparts.setup import PROFILE


def execute():
	fields = []
	after = "payment_reconciliation"
	for name, label, kind in (
		("shop_drawer_movement", "Other drawer cash (in minus out)", "Currency"),
		("shop_drawer_reference", "Cash movement voucher references", "Small Text"),
		("shop_drawer_confirmed", "I counted the cash and entered the closing amount", "Check"),
		("shop_drawer_note", "Reason for cash difference", "Small Text"),
	):
		fields.append(dict(fieldname=name, label=label, fieldtype=kind, insert_after=after,
			no_copy=1, depends_on=f'eval:doc.pos_profile == "{PROFILE}"'))
		after = name
	create_custom_fields({"POS Closing Entry": fields})
