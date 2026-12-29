# services/sales_service.py

from datetime import datetime
from services import data_service
from services import stock_service

ENTITY = "sales"
ITEMS_ENTITY = "sale_items"
ID_FIELD = "sale_id"
ITEM_ID_FIELD = "sale_item_id"


def list_sales():
    return data_service.load_data(ENTITY)


def list_sale_items():
    return data_service.load_data(ITEMS_ENTITY)


def create_sale(customer_name, items):
    """
    items = [{"product_id": 1, "quantity": 2, "unit_price": 60000}, ...]
    """
    if not customer_name.strip():
        return None, "Customer name cannot be empty."

    if not items:
        return None, "Sale must contain at least one item."

    # Har item validate + stock check (same product ki lines ko jor kar)
    requested = {}
    for it in items:
        prod = data_service.find_by_id("products", "product_id", it["product_id"])
        if not prod:
            return None, f"Product ID {it['product_id']} does not exist."
        if it["quantity"] <= 0:
            return None, "Item quantity must be greater than 0."
        if it["unit_price"] < 0:
            return None, "Unit price cannot be negative."
        pid = it["product_id"]
        requested[pid] = requested.get(pid, 0) + it["quantity"]
        if prod["quantity"] < requested[pid]:
            return None, (
                f"Insufficient stock for '{prod['product_name']}'. "
                f"Available: {prod['quantity']}, Requested: {requested[pid]}"
            )

    # Sale record banao
    sales = list_sales()
    new_sid = data_service.next_id(ENTITY, ID_FIELD)
    total = sum(it["quantity"] * it["unit_price"] for it in items)

    sale = {
        "sale_id": new_sid,
        "customer_name": customer_name,
        "sale_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_amount": round(total, 2),
    }
    sales.append(sale)
    data_service.save_data(ENTITY, sales)

    # Sale Items + stock deduct + OUT movement
    sale_items = list_sale_items()
    for it in items:
        item_id = data_service.next_id(ITEMS_ENTITY, ITEM_ID_FIELD)
        subtotal = round(it["quantity"] * it["unit_price"], 2)
        sale_items.append({
            "sale_item_id": item_id,
            "sale_id": new_sid,
            "product_id": it["product_id"],
            "quantity": it["quantity"],
            "unit_price": it["unit_price"],
            "subtotal": subtotal,
        })
        # Stock OUT
        stock_service.decrease_stock(it["product_id"], it["quantity"])
        stock_service.add_movement(
            it["product_id"], "OUT", it["quantity"], new_sid, f"Sale #{new_sid}"
        )

    data_service.save_data(ITEMS_ENTITY, sale_items)
    return sale, None


def sale_receipt(sale_id):
    """Ek sale ka complete receipt return karo."""
    sales = list_sales()
    sale = next((s for s in sales if s["sale_id"] == sale_id), None)
    if not sale:
        return None

    items = list_sale_items()
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    receipt_items = []
    for it in items:
        if it["sale_id"] == sale_id:
            prod = products.get(it["product_id"], {})
            receipt_items.append({
                "product_name": prod.get("product_name", "Unknown"),
                "quantity": it["quantity"],
                "unit_price": it["unit_price"],
                "subtotal": it["subtotal"],
            })

    return {
        "sale_id": sale["sale_id"],
        "customer_name": sale["customer_name"],
        "sale_date": sale["sale_date"],
        "total_amount": sale["total_amount"],
        "items": receipt_items,
    }


def sales_history():
    """Saari sales ka history."""
    return list_sales()


def items_for_sale(sale_id):
    """Ek sale ke saare items (join ke sath)."""
    items = list_sale_items()
    products = {p["product_id"]: p for p in data_service.load_data("products")}
    result = []
    for it in items:
        if it["sale_id"] == sale_id:
            prod = products.get(it["product_id"], {})
            result.append({
                "product_name": prod.get("product_name", "Unknown"),
                "quantity": it["quantity"],
                "unit_price": it["unit_price"],
                "subtotal": it["subtotal"],
            })
    return result