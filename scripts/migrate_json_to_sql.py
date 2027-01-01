"""
InventoryPulse – Migrate JSON data to SQLite
Run: python scripts/migrate_json_to_sql.py
"""

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from database.db_connection import db_cursor, init_db

DATA_DIR = os.path.join(BASE_DIR, "data")


def load_json(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        print(f"⚠️  Missing: {filename}")
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data if isinstance(data, list) else []


def migrate():
    print("=" * 55)
    print("  InventoryPulse – JSON → SQLite Migration")
    print("=" * 55)

    # Ensure schema exists
    init_db(seed=False)

    categories = load_json("categories.json")
    suppliers = load_json("suppliers.json")
    products = load_json("products.json")
    purchases = load_json("purchases.json")
    purchase_items = load_json("purchase_items.json")
    sales = load_json("sales.json")
    sale_items = load_json("sale_items.json")
    stock_movements = load_json("stock_movements.json")

    with db_cursor(commit=True) as cur:
        # Categories
        for c in categories:
            cur.execute(
                "INSERT OR IGNORE INTO categories (category_id, name, description) VALUES (?, ?, ?)",
                (c.get("category_id"), c.get("name"), c.get("description", ""))
            )

        # Suppliers
        for s in suppliers:
            cur.execute(
                "INSERT OR IGNORE INTO suppliers (supplier_id, name, phone, email, address) VALUES (?, ?, ?, ?, ?)",
                (s.get("supplier_id"), s.get("name"), s.get("phone", ""), s.get("email", ""), s.get("address", ""))
            )

        # Products
        for p in products:
            cur.execute(
                """INSERT OR IGNORE INTO products 
                   (product_id, name, category_id, supplier_id, purchase_price, selling_price, quantity, reorder_level)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (p.get("product_id"), p.get("name"), p.get("category_id"), p.get("supplier_id"),
                 p.get("purchase_price", 0), p.get("selling_price", 0),
                 p.get("quantity", 0), p.get("reorder_level", 5))
            )

        # Purchases
        for p in purchases:
            cur.execute(
                "INSERT OR IGNORE INTO purchases (purchase_id, supplier_id, purchase_date, total_amount) VALUES (?, ?, ?, ?)",
                (p.get("purchase_id"), p.get("supplier_id"), p.get("purchase_date"), p.get("total_amount", 0))
            )

        # Purchase Items
        for pi in purchase_items:
            cur.execute(
                """INSERT OR IGNORE INTO purchase_items 
                   (purchase_item_id, purchase_id, product_id, quantity, unit_price, subtotal)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (pi.get("purchase_item_id"), pi.get("purchase_id"), pi.get("product_id"),
                 pi.get("quantity"), pi.get("unit_price"), pi.get("subtotal"))
            )

        # Sales
        for s in sales:
            cur.execute(
                "INSERT OR IGNORE INTO sales (sale_id, customer_name, sale_date, total_amount) VALUES (?, ?, ?, ?)",
                (s.get("sale_id"), s.get("customer_name", ""), s.get("sale_date"), s.get("total_amount", 0))
            )

        # Sale Items
        for si in sale_items:
            cur.execute(
                """INSERT OR IGNORE INTO sale_items 
                   (sale_item_id, sale_id, product_id, quantity, unit_price, subtotal)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (si.get("sale_item_id"), si.get("sale_id"), si.get("product_id"),
                 si.get("quantity"), si.get("unit_price"), si.get("subtotal"))
            )

        # Stock Movements
        for m in stock_movements:
            cur.execute(
                """INSERT OR IGNORE INTO stock_movements 
                   (movement_id, product_id, movement_type, quantity, reason, movement_date)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (m.get("movement_id"), m.get("product_id"), m.get("movement_type"),
                 m.get("quantity"), m.get("reason", ""), m.get("movement_date"))
            )

    print(f"✅ Migrated: {len(categories)} categories, {len(suppliers)} suppliers, {len(products)} products")
    print(f"✅ Migrated: {len(purchases)} purchases, {len(purchase_items)} purchase items")
    print(f"✅ Migrated: {len(sales)} sales, {len(sale_items)} sale items")
    print(f"✅ Migrated: {len(stock_movements)} stock movements")


if __name__ == "__main__":
    migrate()