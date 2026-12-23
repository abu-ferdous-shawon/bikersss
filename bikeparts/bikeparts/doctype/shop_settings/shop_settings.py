import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt


class ShopSettings(Document):
	def validate(self):
		if self.company and frappe.get_cached_value("Company", self.company, "default_currency") != "BDT":
			frappe.throw(_("Choose a business that uses Bangladeshi taka (BDT)."))

		if self.pos_profile and self.company != frappe.get_cached_value("POS Profile", self.pos_profile, "company"):
			frappe.throw(_("Choose a checkout setup for this business."))

		if flt(self.return_approval_amount) < 0 or (self.return_approval_days or 0) < 0:
			frappe.throw(_("Enter a return approval amount and age of zero or higher."))
