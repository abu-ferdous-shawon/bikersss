from bikeparts.inventory import get_stock_alerts
from bikeparts.reporting import column, matching_rows


def execute(filters=None):
	columns = [column("sku", "Product", "Link", "Item"), column("product", "Product Name"),
		column("quantity", "On Hand", "Float"), column("minimum", "Minimum", "Float")]
	return columns, matching_rows(get_stock_alerts(), (filters or {}).get("search"))
