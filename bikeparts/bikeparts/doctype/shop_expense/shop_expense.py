import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt

from erpnext.accounts.doctype.sales_invoice.sales_invoice import get_mode_of_payment_account


def expense_group(company):
	group = frappe.db.get_value("Account", {"company": company, "account_name": "Shop Expenses", "is_group": 1})
	if not group:
		frappe.throw(_("Set up the shop expense accounts first."))
	return group


@frappe.whitelist()
def category_group():
	frappe.has_permission("Shop Expense", "read", throw=True)
	return expense_group(frappe.db.get_single_value("Shop Settings", "company"))


class ShopExpense(Document):
	def validate(self):
		self.company_name = frappe.db.get_single_value("Shop Settings", "company")
		self.amount = flt(self.amount, self.precision("amount"))
		if self.amount <= 0 or not (self.description or "").strip():
			frappe.throw(_("Enter a positive amount and a description."))
		self.journal_entry = None
		group = expense_group(self.company_name)
		if not frappe.db.exists("Account", {"name": self.category, "parent_account": group,
			"company": self.company_name, "is_group": 0, "disabled": 0, "root_type": "Expense"}):
			frappe.throw(_("Choose an active shop expense category."))
		if not frappe.db.exists("Mode of Payment", {"name": self.mode_of_payment, "enabled": 1}):
			frappe.throw(_("Choose an active payment method."))
		self.funds_account = get_mode_of_payment_account(self.mode_of_payment, self.company_name)["account"]
		if not frappe.db.exists("Account", {"name": self.funds_account, "company": self.company_name,
			"account_type": ["in", ["Cash", "Bank"]], "account_currency": "BDT", "disabled": 0, "is_group": 0}):
			frappe.throw(_("Choose a payment method linked to a shop cash or bank account."))

	def before_submit(self):
		self.check_permission("submit")
		cost_center = frappe.get_cached_value("Company", self.company_name, "cost_center")
		voucher = frappe.get_doc(doctype="Journal Entry", voucher_type="Journal Entry",
			company=self.company_name, posting_date=self.posting_date,
			user_remark=f"{self.name} · {self.description}",
			accounts=[
				dict(account=self.category, debit_in_account_currency=self.amount, cost_center=cost_center),
				dict(account=self.funds_account, credit_in_account_currency=self.amount, cost_center=cost_center),
			])
		# Expense submission authorizes only the two validated lines above.
		voucher.flags.ignore_permissions = True
		voucher.insert().submit()
		self.journal_entry = voucher.name

	def before_cancel(self):
		self.check_permission("cancel")
		self.journal_entry = self.get_doc_before_save().journal_entry

	def on_cancel(self):
		voucher = frappe.get_doc("Journal Entry", self.journal_entry)
		if voucher.docstatus == 1:
			voucher.flags.ignore_permissions = True
			voucher.cancel()
