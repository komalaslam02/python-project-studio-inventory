# services/purchase_service.py

from datetime import datetime
from services import data_service
from services import stock_service

ENTITY = "purchases"
ITEMS_ENTITY = "purchase_items"
ID_FIELD = "purchase_id"
ITEM_ID_FIELD = "purchase_item_id"


def list_purchases():
    return data_service.load_data(ENTITY)


def list_purchase_items():
    return data_service.load_data(ITEMS_ENTITY)


def create_purchase(supplier_id, items):
    """
    items = list of dicts: [{"product_id": 1, "quantity": 5, "unit_cost": 100}, ...]
    """
    # Supplier validate
    if not data_service.find_by_id("suppliers", "supplier_id", supplier_id):
        return None, f"Supplier ID {supplier_id} does not exist."

    if not items:
        return None, "Purchase must contain at least one item."

    # Har item validate
    for it in items:
        prod = data_service.find_by_id("products", "product_id", it["product_id"])
        if not prod:
            return None, f"Product ID {it['product_id']} does not exist."
        if it["quantity"] <= 0:
            return None, "Item quantity must be greater than 0."
        if it["unit_cost"] < 0:
            return None, "Unit cost cannot be negative."

    # Purchase record banao
    purchases = list_purchases()
    new_pid = data_service.next_id(ENTITY, ID_FIELD)
    total = sum(it["quantity"] * it["unit_cost"] for it in items)

    purchase = {
        "purchase_id": new_pid,
        "supplier_id": supplier_id,
        "purchase_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_amount": round(total, 2),
        "status": "Confirmed",
    }
    purchases.append(purchase)
    data_service.save_data(ENTITY, purchases)

    # Purchase Items add karo + stock update + movement
    purchase_items = list_purchase_items()
    for it in items:
        item_id = data_service.next_id(ITEMS_ENTITY, ITEM_ID_FIELD)
        subtotal = round(it["quantity"] * it["unit_cost"], 2)
        purchase_items.append({
            "purchase_item_id": item_id,
            "purchase_id": new_pid,
            "product_id": it["product_id"],
            "quantity": it["quantity"],
            "unit_cost": it["unit_cost"],
            "subtotal": subtotal,
        })
        # Stock IN
        stock_service.increase_stock(it["product_id"], it["quantity"])
        # Movement record
        stock_service.add_movement(
            it["product_id"], "IN", it["quantity"], new_pid, f"Purchase #{new_pid}"
        )

    data_service.save_data(ITEMS_ENTITY, purchase_items)
    return purchase, None


def purchase_history():
    """Purchases + supplier name + items + product names."""
    purchases = list_purchases()
    suppliers = {s["supplier_id"]: s for s in data_service.load_data("suppliers")}
    items = list_purchase_items()
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    history = []
    for pur in purchases:
        sup = suppliers.get(pur["supplier_id"], {})
        pur_items = []
        for it in items:
            if it["purchase_id"] == pur["purchase_id"]:
                prod = products.get(it["product_id"], {})
                pur_items.append({
                    "product_name": prod.get("product_name", "Unknown"),
                    "quantity": it["quantity"],
                    "unit_cost": it["unit_cost"],
                    "subtotal": it["subtotal"],
                })
        history.append({
            "purchase_id": pur["purchase_id"],
            "supplier_name": sup.get("supplier_name", "Unknown"),
            "purchase_date": pur["purchase_date"],
            "total_amount": pur["total_amount"],
            "status": pur["status"],
            "items": pur_items,
        })
    return history


def purchases_by_supplier(supplier_id):
    return [p for p in list_purchases() if p["supplier_id"] == supplier_id]