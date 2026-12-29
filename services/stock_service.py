# services/stock_service.py

from datetime import datetime
from services import data_service

ENTITY = "stock_movements"
ID_FIELD = "movement_id"


def list_movements():
    return data_service.load_data(ENTITY)


def add_movement(product_id, movement_type, quantity, reference_id, reason):
    """Naya stock movement record banao."""
    movements = list_movements()
    new_id = data_service.next_id(ENTITY, ID_FIELD)
    movement = {
        "movement_id": new_id,
        "product_id": product_id,
        "movement_type": movement_type,  # IN / OUT / ADJUSTMENT
        "quantity": quantity,
        "reference_id": reference_id,
        "movement_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "reason": reason,
    }
    movements.append(movement)
    data_service.save_data(ENTITY, movements)
    return movement


def increase_stock(product_id, qty):
    """Product ka stock barhao."""
    products = data_service.load_data("products")
    for p in products:
        if p["product_id"] == product_id:
            p["quantity"] += qty
            data_service.save_data("products", products)
            return p
    return None


def decrease_stock(product_id, qty):
    """Product ka stock kam karo (agar kaafi ho)."""
    products = data_service.load_data("products")
    for p in products:
        if p["product_id"] == product_id:
            if p["quantity"] < qty:
                return None
            p["quantity"] -= qty
            data_service.save_data("products", products)
            return p
    return None


def adjust_stock(product_id, new_quantity, reason):
    """Manual adjustment."""
    products = data_service.load_data("products")
    for p in products:
        if p["product_id"] == product_id:
            diff = new_quantity - p["quantity"]
            p["quantity"] = new_quantity
            data_service.save_data("products", products)
            add_movement(product_id, "ADJUSTMENT", diff, None, reason)
            return p
    return None


def movements_for_product(product_id):
    return [m for m in list_movements() if m["product_id"] == product_id]


def low_stock_products():
    products = data_service.load_data("products")
    return [p for p in products if 0 < p["quantity"] <= p["reorder_level"]]


def out_of_stock_products():
    products = data_service.load_data("products")
    return [p for p in products if p["quantity"] == 0]


def current_stock_view():
    """Products + category/supplier names ke sath stock view."""
    products = data_service.load_data("products")
    categories = {c["category_id"]: c["category_name"]
                  for c in data_service.load_data("categories")}
    suppliers = {s["supplier_id"]: s["supplier_name"]
                 for s in data_service.load_data("suppliers")}

    result = []
    for p in products:
        result.append({
            "product_id": p["product_id"],
            "product_name": p["product_name"],
            "category_name": categories.get(p["category_id"], "Unknown"),
            "supplier_name": suppliers.get(p["supplier_id"], "Unknown"),
            "quantity": p["quantity"],
            "reorder_level": p["reorder_level"],
            "status": (
                "OUT OF STOCK" if p["quantity"] == 0
                else "LOW STOCK" if p["quantity"] <= p["reorder_level"]
                else "OK"
            ),
        })
    return result