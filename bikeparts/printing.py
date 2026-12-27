from base64 import b64encode

import frappe
from barcode import Code128
from barcode.writer import SVGWriter
from frappe import _


def shop_barcode_image(value):
	if not value or not value.isascii() or not value.isprintable():
		frappe.throw(_("Use a printable ASCII barcode for this label."))
	svg = Code128(value, writer=SVGWriter()).render({
		"module_width": 0.375, "module_height": 12, "quiet_zone": 4, "write_text": False,
	})
	return "data:image/svg+xml;base64," + b64encode(svg).decode("ascii")
