app_name = "bikeparts"
app_title = "bikeparts"
app_publisher = "olle"
app_description = "bikeparts"
app_email = "olle@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "bikeparts",
# 		"logo": "/assets/bikeparts/logo.png",
# 		"title": "bikeparts",
# 		"route": "/bikeparts",
# 		"has_permission": "bikeparts.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `bikeparts/dock/bikeparts/bikeparts.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/bikeparts/css/bikeparts.css"
# app_include_js = "/assets/bikeparts/js/bikeparts.js"

# include js, css files in header of web template
# web_include_css = "/assets/bikeparts/css/bikeparts.css"
# web_include_js = "/assets/bikeparts/js/bikeparts.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "bikeparts/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
    "Sales Invoice": "public/js/counter_bill.js",
    "Purchase Order": "public/js/purchase_order.js",
    "Item": "public/js/item.js",
    "Customer": "public/js/customer.js",
    "Supplier": "public/js/supplier.js",
}
doctype_list_js = {
    "Purchase Order": "public/js/purchase_order_list.js",
    "Item": "public/js/item_list.js",
    "Customer": "public/js/customer_list.js",
    "Supplier": "public/js/supplier_list.js",
}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "bikeparts/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "bikeparts.utils.jinja_methods",
# 	"filters": "bikeparts.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "bikeparts.install.before_install"
# after_install = "bikeparts.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "bikeparts.uninstall.before_uninstall"
# after_uninstall = "bikeparts.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "bikeparts.utils.before_app_install"
# after_app_install = "bikeparts.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "bikeparts.utils.before_app_uninstall"
# after_app_uninstall = "bikeparts.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "bikeparts.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "bikeparts.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["bikeparts.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"bikeparts.tasks.all"
# 	],
# 	"daily": [
# 		"bikeparts.tasks.daily"
# 	],
# 	"hourly": [
# 		"bikeparts.tasks.hourly"
# 	],
# 	"weekly": [
# 		"bikeparts.tasks.weekly"
# 	],
# 	"monthly": [
# 		"bikeparts.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "bikeparts.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "bikeparts.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "bikeparts.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "bikeparts.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["bikeparts.utils.before_request"]
# after_request = ["bikeparts.utils.after_request"]

# Job Events
# ----------
# before_job = ["bikeparts.utils.before_job"]
# after_job = ["bikeparts.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"bikeparts.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


required_apps = ["erpnext"]

after_migrate = [
    "bikeparts.setup.configure_shop",
    "bikeparts.wording.apply",
]

extend_bootinfo = "bikeparts.navigation.configure_desk"

add_to_apps_screen = [
	{
		"name": "bikeparts",
		"title": "Bike Parts",
		"route": "/desk/bike-shop",
		"has_permission": "bikeparts.navigation.can_open_shop",
	},
]

after_install = [
    "bikeparts.setup.install",
    "bikeparts.inventory.install",
    "bikeparts.patches.install_purchases.execute",
    "bikeparts.patches.install_counter.execute",
    "bikeparts.fields.apply",
    "bikeparts.fields.simplify_shop_views",
    "bikeparts.wording.apply",
    "bikeparts.patches.grant_counter_closing.execute",
    "bikeparts.patches.install_returns.execute",
    "bikeparts.patches.install_printing.execute",
    "bikeparts.patches.install_drawer_closing.execute",
]
app_include_js = ["/assets/bikeparts/js/stock_actions.js", "/assets/bikeparts/js/shop_shell.js"]
app_include_css = ["/assets/bikeparts/css/shop_records.css", "/assets/bikeparts/css/shop_ui.css"]
setup_wizard_complete = ["bikeparts.setup.configure_shop", "bikeparts.inventory.setup_stock_masters"]

doc_events = {
	"POS Closing Entry": {"validate": "bikeparts.counter.reconcile_drawer"},
	"Sales Invoice": {
		"before_submit": "bikeparts.counter.validate_sale",
		"before_cancel": "bikeparts.counter.validate_cancellation",
	},
	"Purchase Order": {"before_validate": "bikeparts.purchases.prepare_order"},
	"Purchase Receipt": {"before_submit": "bikeparts.purchases.validate_posting"},
	"Purchase Invoice": {"before_submit": "bikeparts.purchases.validate_posting"},
	"Customer": {"validate": ["bikeparts.customers.validate_credit_limit", "bikeparts.counter.set_customer_price_list"]},
	"Item": {"validate": "bikeparts.inventory.validate_item"},
	"Stock Entry": {"before_submit": "bikeparts.inventory.validate_stock_posting"},
	"Stock Reconciliation": {"before_submit": "bikeparts.inventory.validate_stock_posting"},
}

page_js = {"point-of-sale": "public/js/counter.js", "bike-shop": "public/js/shop_ui.js"}
jinja = {"methods": ["bikeparts.printing.shop_barcode_image"]}
extend_doctype_class = {"Sales Invoice": ["bikeparts.counter.CounterPriceListMixin"]}
override_whitelisted_methods = {
	"erpnext.selling.page.point_of_sale.point_of_sale.get_customer_recent_transactions": "bikeparts.counter.customer_sales",
	"erpnext.selling.page.point_of_sale.point_of_sale.get_past_order_list": "bikeparts.counter.past_sales",
	"erpnext.selling.page.point_of_sale.point_of_sale.get_pos_profile_data": "bikeparts.counter.get_profile",
}
