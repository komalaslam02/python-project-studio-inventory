# services/report_service.py

from services import data_service


# ==========================================
# JOIN-LIKE OPERATIONS
# ==========================================

def product_category_supplier_report():
    """Product + Category + Supplier combined report."""
    products = data_service.load_data("products")
    categories = {c["category_id"]: c for c in data_service.load_data("categories")}
    suppliers = {s["supplier_id"]: s for s in data_service.load_data("suppliers")}

    result = []
    for p in products:
        cat = categories.get(p["category_id"], {})
        sup = suppliers.get(p["supplier_id"], {})
        result.append({
            "product_id": p["product_id"],
            "product_name": p["product_name"],
            "category_name": cat.get("category_name", "Unknown"),
            "supplier_name": sup.get("supplier_name", "Unknown"),
            "purchase_price": p["purchase_price"],
            "selling_price": p["selling_price"],
            "quantity": p["quantity"],
        })
    return result


def purchase_supplier_items_report():
    """Purchase + Supplier + Purchase Items + Products combined report."""
    purchases = data_service.load_data("purchases")
    suppliers = {s["supplier_id"]: s for s in data_service.load_data("suppliers")}
    items = data_service.load_data("purchase_items")
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    result = []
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
        result.append({
            "purchase_id": pur["purchase_id"],
            "supplier_name": sup.get("supplier_name", "Unknown"),
            "purchase_date": pur["purchase_date"],
            "items": pur_items,
            "total_amount": pur["total_amount"],
            "status": pur["status"],
        })
    return result


def sale_items_products_report():
    """Sale + Sale Items + Products combined report."""
    sales = data_service.load_data("sales")
    items = data_service.load_data("sale_items")
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    result = []
    for sale in sales:
        sale_items = []
        for it in items:
            if it["sale_id"] == sale["sale_id"]:
                prod = products.get(it["product_id"], {})
                sale_items.append({
                    "product_name": prod.get("product_name", "Unknown"),
                    "quantity": it["quantity"],
                    "unit_price": it["unit_price"],
                    "subtotal": it["subtotal"],
                })
        result.append({
            "sale_id": sale["sale_id"],
            "customer_name": sale["customer_name"],
            "sale_date": sale["sale_date"],
            "items": sale_items,
            "total_amount": sale["total_amount"],
        })
    return result


def product_stock_movements_report():
    """Product + Stock Movements combined report."""
    movements = data_service.load_data("stock_movements")
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    result = []
    for m in movements:
        prod = products.get(m["product_id"], {})
        result.append({
            "product_name": prod.get("product_name", "Unknown"),
            "movement_type": m["movement_type"],
            "quantity": m["quantity"],
            "movement_date": m["movement_date"],
            "reason": m["reason"],
        })
    return result


# ==========================================
# RELATIONSHIP DEMONSTRATIONS
# ==========================================

def products_in_category(category_id):
    """Selected category ke saare products (name + category)."""
    products = data_service.load_data("products")
    categories = {c["category_id"]: c for c in data_service.load_data("categories")}
    cat = categories.get(category_id, {})
    return [
        {
            "product_id": p["product_id"],
            "product_name": p["product_name"],
            "category_name": cat.get("category_name", "Unknown"),
        }
        for p in products if p["category_id"] == category_id
    ]


def products_by_supplier(supplier_id):
    """Selected supplier ke saare products."""
    products = data_service.load_data("products")
    suppliers = {s["supplier_id"]: s for s in data_service.load_data("suppliers")}
    sup = suppliers.get(supplier_id, {})
    return [
        {
            "product_id": p["product_id"],
            "product_name": p["product_name"],
            "supplier_name": sup.get("supplier_name", "Unknown"),
        }
        for p in products if p["supplier_id"] == supplier_id
    ]


def purchases_for_supplier(supplier_id):
    """Selected supplier ki saari purchases."""
    purchases = data_service.load_data("purchases")
    return [p for p in purchases if p["supplier_id"] == supplier_id]


def items_in_sale(sale_id):
    """Specific sale ke saare items."""
    items = data_service.load_data("sale_items")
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


def transactions_for_product(product_id):
    """Selected product ki saari transactions (purchases + sales + movements)."""
    purchase_items = [pi for pi in data_service.load_data("purchase_items")
                      if pi["product_id"] == product_id]
    sale_items = [si for si in data_service.load_data("sale_items")
                  if si["product_id"] == product_id]
    movements = [m for m in data_service.load_data("stock_movements")
                 if m["product_id"] == product_id]
    return {
        "purchase_items": purchase_items,
        "sale_items": sale_items,
        "stock_movements": movements,
    }

# ==========================================
# MODULE 9: REPORTS & ANALYTICS
# ==========================================

def inventory_report():
    """Complete inventory analytics."""
    products = data_service.load_data("products")
    categories = data_service.load_data("categories")

    total_products = len(products)
    total_categories = len(categories)
    total_stock = sum(p["quantity"] for p in products)
    total_purchase_value = round(sum(p["purchase_price"] * p["quantity"] for p in products), 2)
    total_selling_value = round(sum(p["selling_price"] * p["quantity"] for p in products), 2)

    low_stock = [p for p in products if 0 < p["quantity"] <= p["reorder_level"]]
    out_of_stock = [p for p in products if p["quantity"] == 0]

    highest = max(products, key=lambda p: p["selling_price"]) if products else None
    lowest = min(products, key=lambda p: p["selling_price"]) if products else None

    return {
        "total_products": total_products,
        "total_categories": total_categories,
        "total_stock": total_stock,
        "total_purchase_value": total_purchase_value,
        "total_selling_value": total_selling_value,
        "low_stock": low_stock,
        "out_of_stock": out_of_stock,
        "highest_priced": highest,
        "lowest_priced": lowest,
    }


def supplier_report():
    """Supplier analytics."""
    suppliers = data_service.load_data("suppliers")
    products = data_service.load_data("products")
    purchases = data_service.load_data("purchases")

    supplier_stats = []
    for s in suppliers:
        sid = s["supplier_id"]
        prods = [p for p in products if p["supplier_id"] == sid]
        purs = [p for p in purchases if p["supplier_id"] == sid]
        total_purchase_value = round(sum(p["total_amount"] for p in purs), 2)
        supplier_stats.append({
            "supplier_id": sid,
            "supplier_name": s["supplier_name"],
            "products_count": len(prods),
            "purchases_count": len(purs),
            "total_purchase_value": total_purchase_value,
        })

    highest = max(supplier_stats, key=lambda x: x["total_purchase_value"]) if supplier_stats else None

    return {
        "total_suppliers": len(suppliers),
        "supplier_stats": supplier_stats,
        "highest_value_supplier": highest,
    }


def sales_report():
    """Sales analytics."""
    sales = data_service.load_data("sales")
    sale_items = data_service.load_data("sale_items")
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    total_sales = len(sales)
    total_revenue = round(sum(s["total_amount"] for s in sales), 2)
    total_products_sold = sum(si["quantity"] for si in sale_items)

    # Best-selling product (by quantity sold)
    qty_by_product = {}
    for si in sale_items:
        pid = si["product_id"]
        qty_by_product[pid] = qty_by_product.get(pid, 0) + si["quantity"]

    best_selling = None
    if qty_by_product:
        best_pid = max(qty_by_product, key=qty_by_product.get)
        prod = products.get(best_pid, {})
        best_selling = {
            "product_id": best_pid,
            "product_name": prod.get("product_name", "Unknown"),
            "quantity_sold": qty_by_product[best_pid],
        }

    # Highest-value sale
    highest_sale = max(sales, key=lambda s: s["total_amount"]) if sales else None

    # Sales grouped by date (YYYY-MM-DD)
    grouped = {}
    for s in sales:
        day = s["sale_date"][:10]
        grouped[day] = round(grouped.get(day, 0) + s["total_amount"], 2)

    return {
        "total_sales": total_sales,
        "total_revenue": total_revenue,
        "total_products_sold": total_products_sold,
        "best_selling_product": best_selling,
        "highest_value_sale": highest_sale,
        "sales_by_date": grouped,
    }


def purchase_report():
    """Purchase analytics."""
    purchases = data_service.load_data("purchases")
    purchase_items = data_service.load_data("purchase_items")
    suppliers = {s["supplier_id"]: s for s in data_service.load_data("suppliers")}
    products = {p["product_id"]: p for p in data_service.load_data("products")}

    total_purchases = len(purchases)
    total_expenditure = round(sum(p["total_amount"] for p in purchases), 2)

    # Most frequently purchased product (by quantity)
    qty_by_product = {}
    for pi in purchase_items:
        pid = pi["product_id"]
        qty_by_product[pid] = qty_by_product.get(pid, 0) + pi["quantity"]

    most_purchased = None
    if qty_by_product:
        top_pid = max(qty_by_product, key=qty_by_product.get)
        prod = products.get(top_pid, {})
        most_purchased = {
            "product_id": top_pid,
            "product_name": prod.get("product_name", "Unknown"),
            "quantity_purchased": qty_by_product[top_pid],
        }

    # Purchases grouped by supplier
    grouped = {}
    for p in purchases:
        sid = p["supplier_id"]
        name = suppliers.get(sid, {}).get("supplier_name", f"Supplier {sid}")
        grouped[name] = round(grouped.get(name, 0) + p["total_amount"], 2)

    return {
        "total_purchases": total_purchases,
        "total_expenditure": total_expenditure,
        "most_purchased_product": most_purchased,
        "purchases_by_supplier": grouped,
    }