import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt


class ShopSettings(Document):
	def validate(self):
		if not 0 <= flt(self.cashier_discount_limit) <= 100:
			frappe.throw(_("Enter a cashier discount limit between 0 and 100."))
		if self.company and frappe.get_cached_value("Company", self.company, "default_currency") != "BDT":
			frappe.throw(_("Choose a business that uses Bangladeshi taka (BDT)."))

		if self.has_value_changed("company") and self.company and frappe.db.get_value("Company", self.company, "is_group"):
			frappe.throw(_("Choose a shop business that can record sales."))

		if self.pos_profile and not frappe.db.exists("POS Profile", {"name": self.pos_profile, "company": self.company, "disabled": 0}):
			frappe.throw(_("Choose a checkout setup for this business."))

		if flt(self.return_approval_amount) < 0 or (self.return_approval_days or 0) < 0:
			frappe.throw(_("Enter a return approval amount and age of zero or higher."))


def _settings():
	settings = frappe.get_single("Shop Settings")
	settings.check_permission("write")
	return settings


def _profile(settings):
	if not settings.pos_profile:
		frappe.throw(_("Choose a checkout setup and save Settings first."))
	profile = frappe.get_doc("POS Profile", settings.pos_profile, check_permission="write")
	if profile.disabled or profile.company != settings.company:
		frappe.throw(_("Choose an active checkout setup for this business."))
	return profile


@frappe.whitelist(methods=["GET"])
def get_business_options():
	settings = _settings()
	company = frappe.get_doc("Company", settings.company, check_permission="read")
	return {"phone": company.phone_no, "email": company.email, "logo": company.company_logo}


@frappe.whitelist(methods=["POST"])
def save_business(phone: str = "", email: str = "", logo: str = ""):
	settings = _settings()
	company = frappe.get_doc("Company", settings.company, for_update=True, check_permission="write")
	company.update({"phone_no": phone, "email": email, "company_logo": logo})
	company.save()


@frappe.whitelist(methods=["GET"])
def get_checkout_options():
	profile = _profile(_settings())
	return {
		"tax": profile.taxes_and_charges,
		"methods": [row.mode_of_payment for row in profile.payments],
		"default_method": next((row.mode_of_payment for row in profile.payments if row.default), None),
	}


@frappe.whitelist(methods=["POST"])
def save_checkout(choice: str, value: str = ""):
	profile = _profile(_settings())
	if choice == "tax":
		if value:
			template = frappe.get_doc("Sales Taxes and Charges Template", value, check_permission="read")
			if template.company != profile.company or template.disabled:
				frappe.throw(_("Choose an active sales tax rate for this business."))
		profile.taxes_and_charges = value or None
	elif choice == "payment":
		if value not in [row.mode_of_payment for row in profile.payments]:
			frappe.throw(_("Choose a payment method used at this counter."))
		for row in profile.payments:
			row.default = int(row.mode_of_payment == value)
	else:
		frappe.throw(_("Choose Tax or Payment Methods in Settings."))
	profile.save()


@frappe.whitelist(methods=["POST"])
def invite_staff(first_name: str, email: str, role: str):
	from bikeparts.shop_roles import SHOP_ROLES

	_settings()
	if role not in SHOP_ROLES or not first_name.strip():
		frappe.throw(_("Enter a name and choose a shop role."))
	if frappe.db.exists("User", email.strip().lower()):
		frappe.throw(_("This email already has an account. Open Staff Accounts to manage it."))
	frappe.get_doc(
		doctype="User", first_name=first_name.strip(), email=email.strip(), user_type="System User",
		role_profiles=[{"role_profile": role}], send_welcome_email=1,
	).insert()
