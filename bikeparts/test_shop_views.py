import frappe
from frappe.tests import IntegrationTestCase

from bikeparts.fields import SHOP_LIST_COLUMNS


class TestShopViews(IntegrationTestCase):
	def test_default_list_columns(self):
		for doctype, expected in SHOP_LIST_COLUMNS.items():
			with self.subTest(doctype=doctype):
				self.assertEqual({df.fieldname for df in frappe.get_meta(doctype).fields if df.in_list_view}, expected)

	def test_bill_form_and_item_row(self):
		bill = frappe.get_meta("Sales Invoice")
		line = frappe.get_meta("Sales Invoice Item")
		self.assertTrue(bill.get_field("utm_source").hidden)
		self.assertTrue(line.get_field("page_break").hidden)
		for meta, field in ((bill, "customer"), (bill, "items"), (line, "item_code"), (line, "qty")):
			self.assertFalse(meta.get_field(field).hidden)
