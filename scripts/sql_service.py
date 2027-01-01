"""
InventoryPulse – SQL Service Layer
Provides CRUD + JOIN queries over SQLite.
"""

from database.db_connection import db_cursor, row_to_dict, rows_to_dicts


# ---------------- CATEGORIES ----------------
def get_all_categories():
    with db_cursor() as cur:
        cur.execute("SELECT * FROM categories ORDER BY name")
        return rows_to_dicts(cur.fetchall())

def add_category(name, description=""):
    with db_cursor(commit=True) as cur:
        cur.execute("INSERT INTO categories (name, description) VALUES (?, ?)", (name, description))
        return cur.lastrowid

def delete_category(category_id):
    with db_cursor(commit=True) as cur:
        cur.execute("DELETE FROM categories WHERE category_id = ?", (category_id,))
        return cur.rowcount > 0


# ---------------- SUPPLIERS ----------------
def get_all_suppliers():
    with db_cursor() as cur:
        cur.execute("SELECT * FROM suppliers ORDER BY name")
        return rows_to_dicts(cur.fetchall())

def add_supplier(name, phone="", email="", address=""):
    with db_cursor(commit=True) as cur:
        cur.execute("INSERT INTO suppliers (name, phone, email, address) VALUES (?, ?, ?, ?)",
                    (name, phone, email, address))
        return cur.lastrowid


# ---------------- PRODUCTS + JOINS ----------------
def get_products_with_details():
    """SQL JOIN: Products + Category + Supplier"""
    with db_cursor() as cur:
        cur.execute("""
            SELECT p.product_id, p.name, p.quantity, p.purchase_price, p.selling_price,
                   p.reorder_level,
                   c.name AS category_name,
                   s.name AS supplier_name
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.category_id
            LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
            ORDER BY p.name
        """)
        return rows_to_dicts(cur.fetchall())

def add_product(name, category_id, supplier_id, purchase_price, selling_price, quantity=0, reorder_level=5):
    with db_cursor(commit=True) as cur:
        cur.execute("""
            INSERT INTO products (name, category_id, supplier_id, purchase_price, selling_price, quantity, reorder_level)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, category_id, supplier_id, purchase_price, selling_price, quantity, reorder_level))
        return cur.lastrowid


# ---------------- PURCHASES (Transactional) ----------------
def create_purchase(supplier_id, purchase_date, items):
    """
    items = [{"product_id": 1, "quantity": 5, "unit_price": 100}, ...]
    Automatically updates stock and inserts IN movements.
    """
    with db_cursor(commit=True) as cur:
        total = sum(i["quantity"] * i["unit_price"] for i in items)
        cur.execute("INSERT INTO purchases (supplier_id, purchase_date, total_amount) VALUES (?, ?, ?)",
                    (supplier_id, purchase_date, total))
        purchase_id = cur.lastrowid

        for item in items:
            subtotal = item["quantity"] * item["unit_price"]
            cur.execute("""
                INSERT INTO purchase_items (purchase_id, product_id, quantity, unit_price, subtotal)
                VALUES (?, ?, ?, ?, ?)
            """, (purchase_id, item["product_id"], item["quantity"], item["unit_price"], subtotal))

            cur.execute("UPDATE products SET quantity = quantity + ? WHERE product_id = ?",
                        (item["quantity"], item["product_id"]))

            cur.execute("""
                INSERT INTO stock_movements (product_id, movement_type, quantity, reason, movement_date)
                VALUES (?, 'IN', ?, ?, ?)
            """, (item["product_id"], item["quantity"], f"Purchase #{purchase_id}", purchase_date))

        return purchase_id, total


# ---------------- SALES (Transactional + Stock Check) ----------------
def create_sale(customer_name, sale_date, items):
    """
    items = [{"product_id": 2, "quantity": 1, "unit_price": 250}, ...]
    Prevents sale if stock is insufficient.
    """
    with db_cursor(commit=True) as cur:
        # 1. Stock check
        for item in items:
            cur.execute("SELECT name, quantity FROM products WHERE product_id = ?", (item["product_id"],))
            row = cur.fetchone()
            if not row:
                raise ValueError(f"Product ID {item['product_id']} does not exist")
            if row["quantity"] < item["quantity"]:
                raise ValueError(f"Insufficient stock for '{row['name']}'. Available: {row['quantity']}, Requested: {item['quantity']}")

        # 2. Insert sale
        total = sum(i["quantity"] * i["unit_price"] for i in items)
        cur.execute("INSERT INTO sales (customer_name, sale_date, total_amount) VALUES (?, ?, ?)",
                    (customer_name, sale_date, total))
        sale_id = cur.lastrowid

        # 3. Insert items + deduct stock + OUT movements
        for item in items:
            subtotal = item["quantity"] * item["unit_price"]
            cur.execute("""
                INSERT INTO sale_items (sale_id, product_id, quantity, unit_price, subtotal)
                VALUES (?, ?, ?, ?, ?)
            """, (sale_id, item["product_id"], item["quantity"], item["unit_price"], subtotal))

            cur.execute("UPDATE products SET quantity = quantity - ? WHERE product_id = ?",
                        (item["quantity"], item["product_id"]))

            cur.execute("""
                INSERT INTO stock_movements (product_id, movement_type, quantity, reason, movement_date)
                VALUES (?, 'OUT', ?, ?, ?)
            """, (item["product_id"], item["quantity"], f"Sale #{sale_id}", sale_date))

        return sale_id, total


# ---------------- STOCK ADJUSTMENT ----------------
def adjust_stock(product_id, change, reason, movement_date):
    with db_cursor(commit=True) as cur:
        cur.execute("UPDATE products SET quantity = quantity + ? WHERE product_id = ?",
                    (change, product_id))
        cur.execute("""
            INSERT INTO stock_movements (product_id, movement_type, quantity, reason, movement_date)
            VALUES (?, 'ADJUSTMENT', ?, ?, ?)
        """, (product_id, change, reason, movement_date))


# ---------------- DASHBOARD KPIs ----------------
def get_dashboard_kpis():
    with db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS total_products FROM products")
        total_products = cur.fetchone()["total_products"]

        cur.execute("SELECT COALESCE(SUM(quantity), 0) AS total_units FROM products")
        total_units = cur.fetchone()["total_units"]

        cur.execute("SELECT COUNT(*) AS low_stock FROM products WHERE quantity <= reorder_level")
        low_stock = cur.fetchone()["low_stock"]

        cur.execute("SELECT COALESCE(SUM(quantity * purchase_price), 0) AS inventory_value FROM products")
        inventory_value = cur.fetchone()["inventory_value"]

        return {
            "total_products": total_products,
            "total_stock_units": total_units,
            "low_stock_items": low_stock,
            "inventory_value": round(inventory_value, 2)
        }