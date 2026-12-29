# services/filter_service.py

from services import data_service


# ==========================================
# FILTERING FUNCTIONS
# ==========================================

def filter_products(category_id=None, supplier_id=None,
                    min_price=None, max_price=None,
                    stock_status=None):
    """
    Combined filter:
    - category_id: exact match
    - supplier_id: exact match
    - min_price / max_price: selling_price range
    - stock_status: 'available', 'low', 'out'
    """
    products = data_service.load_data("products")
    result = products

    if category_id is not None:
        result = [p for p in result if p["category_id"] == category_id]

    if supplier_id is not None:
        result = [p for p in result if p["supplier_id"] == supplier_id]

    if min_price is not None:
        result = [p for p in result if p["selling_price"] >= min_price]

    if max_price is not None:
        result = [p for p in result if p["selling_price"] <= max_price]

    if stock_status == "available":
        result = [p for p in result if p["quantity"] > 0]
    elif stock_status == "low":
        result = [p for p in result if 0 < p["quantity"] <= p["reorder_level"]]
    elif stock_status == "out":
        result = [p for p in result if p["quantity"] == 0]

    return result


def filter_purchases(supplier_id=None, product_id=None,
                     date_from=None, date_to=None):
    """Purchase transactions filter."""
    purchases = data_service.load_data("purchases")
    items = data_service.load_data("purchase_items")
    result = purchases

    if supplier_id is not None:
        result = [p for p in result if p["supplier_id"] == supplier_id]

    if product_id is not None:
        pids = {pi["purchase_id"] for pi in items if pi["product_id"] == product_id}
        result = [p for p in result if p["purchase_id"] in pids]

    if date_from:
        result = [p for p in result if p["purchase_date"] >= date_from]
    if date_to:
        result = [p for p in result if p["purchase_date"] <= date_to + " 23:59:59"]

    return result


def filter_sales(product_id=None, date_from=None, date_to=None):
    """Sale transactions filter."""
    sales = data_service.load_data("sales")
    items = data_service.load_data("sale_items")
    result = sales

    if product_id is not None:
        sids = {si["sale_id"] for si in items if si["product_id"] == product_id}
        result = [s for s in result if s["sale_id"] in sids]

    if date_from:
        result = [s for s in result if s["sale_date"] >= date_from]
    if date_to:
        result = [s for s in result if s["sale_date"] <= date_to + " 23:59:59"]

    return result


def filter_movements(movement_type=None, product_id=None,
                     date_from=None, date_to=None):
    """Stock movements filter."""
    movements = data_service.load_data("stock_movements")
    result = movements

    if movement_type:
        result = [m for m in result if m["movement_type"].upper() == movement_type.upper()]
    if product_id is not None:
        result = [m for m in result if m["product_id"] == product_id]
    if date_from:
        result = [m for m in result if m["movement_date"] >= date_from]
    if date_to:
        result = [m for m in result if m["movement_date"] <= date_to + " 23:59:59"]

    return result


# ==========================================
# SORTING FUNCTIONS (using sorted())
# ==========================================

def sort_products(products, sort_by="name", reverse=False):
    """
    sort_by: 'name', 'selling_price', 'quantity', 'purchase_price'
    """
    key_map = {
        "name": lambda p: p["product_name"].lower(),
        "selling_price": lambda p: p["selling_price"],
        "quantity": lambda p: p["quantity"],
        "purchase_price": lambda p: p["purchase_price"],
    }
    key_func = key_map.get(sort_by, key_map["name"])
    return sorted(products, key=key_func, reverse=reverse)


def sort_purchases(purchases, sort_by="date", reverse=False):
    key_map = {
        "date": lambda p: p["purchase_date"],
        "total": lambda p: p["total_amount"],
    }
    return sorted(purchases, key=key_map.get(sort_by, key_map["date"]), reverse=reverse)


def sort_sales(sales, sort_by="date", reverse=False):
    key_map = {
        "date": lambda s: s["sale_date"],
        "total": lambda s: s["total_amount"],
    }
    return sorted(sales, key=key_map.get(sort_by, key_map["date"]), reverse=reverse)