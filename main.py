# main.py

from services import data_service
from services import category_service
from services import supplier_service
from services import product_service
from services import stock_service
from services import purchase_service
from services import sales_service
from services import report_service
from services import filter_service


MENU = """
==========================================
      INVENTORY MANAGEMENT SYSTEM
==========================================
1.  Category Management
2.  Supplier Management
3.  Product Management
4.  Purchase Management
5.  Sales Management
6.  Stock Management
7.  Product Relationship Reports
8.  Filtering and Sorting
9.  Inventory Reports and Analytics
10. Exit
==========================================
"""


# ==========================================
# CATEGORY MANAGEMENT
# ==========================================
def category_menu():
    while True:
        print("""
------------ CATEGORY MANAGEMENT ------------
1. Add Category
2. View All Categories
3. Search Category
4. Update Category
5. Delete Category
6. Back to Main Menu
---------------------------------------------
""")
        choice = input("Enter choice (1-6): ").strip()
        if choice == "1": add_category_ui()
        elif choice == "2": view_categories_ui()
        elif choice == "3": search_category_ui()
        elif choice == "4": update_category_ui()
        elif choice == "5": delete_category_ui()
        elif choice == "6": break
        else: print("❌ Invalid choice.")


def add_category_ui():
    name = input("Category Name: ").strip()
    if not name: print("❌ Name cannot be empty."); return
    desc = input("Description: ").strip()
    cat, err = category_service.add_category(name, desc)
    print(f"❌ {err}" if err else f"✅ Category added: ID={cat['category_id']}, Name={cat['category_name']}")


def view_categories_ui():
    cats = category_service.list_categories()
    if not cats: print("📭 No categories found."); return
    print("\nID  | Name                | Description")
    print("-" * 60)
    for c in cats:
        print(f"{c['category_id']:<3} | {c['category_name']:<19} | {c['description']}")
    print("-" * 60)


def search_category_ui():
    kw = input("Search (Name or ID): ").strip()
    results = category_service.search_category(kw)
    if not results: print("📭 No matching categories."); return
    print("\nID  | Name                | Description")
    print("-" * 60)
    for c in results:
        print(f"{c['category_id']:<3} | {c['category_name']:<19} | {c['description']}")


def update_category_ui():
    try: cid = int(input("Category ID to update: ").strip())
    except ValueError: print("❌ ID must be a number."); return
    new_name = input("New Name (Enter to keep old): ").strip() or None
    new_desc = input("New Description (Enter to keep old): ").strip() or None
    cat, err = category_service.update_category(cid, new_name, new_desc)
    print(f"❌ {err}" if err else f"✅ Category updated: {cat}")


def delete_category_ui():
    try: cid = int(input("Category ID to delete: ").strip())
    except ValueError: print("❌ ID must be a number."); return
    ok, msg = category_service.delete_category(cid)
    print(f"✅ {msg}" if ok else f"❌ {msg}")


# ==========================================
# SUPPLIER MANAGEMENT
# ==========================================
def supplier_menu():
    while True:
        print("""
------------ SUPPLIER MANAGEMENT ------------
1. Add Supplier
2. View All Suppliers
3. Search Supplier
4. Update Supplier
5. Delete Supplier
6. Back to Main Menu
---------------------------------------------
""")
        choice = input("Enter choice (1-6): ").strip()
        if choice == "1": add_supplier_ui()
        elif choice == "2": view_suppliers_ui()
        elif choice == "3": search_supplier_ui()
        elif choice == "4": update_supplier_ui()
        elif choice == "5": delete_supplier_ui()
        elif choice == "6": break
        else: print("❌ Invalid choice.")


def add_supplier_ui():
    name = input("Supplier Name: ").strip()
    if not name: print("❌ Name cannot be empty."); return
    contact = input("Contact Person: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()
    sup, err = supplier_service.add_supplier(name, contact, phone, email, address)
    print(f"❌ {err}" if err else f"✅ Supplier added: ID={sup['supplier_id']}, Name={sup['supplier_name']}")


def view_suppliers_ui():
    sups = supplier_service.list_suppliers()
    if not sups: print("📭 No suppliers found."); return
    print("\nID  | Name                | Contact       | Phone       | Email")
    print("-" * 80)
    for s in sups:
        print(f"{s['supplier_id']:<3} | {s['supplier_name']:<19} | {s['contact_person']:<13} | {s['phone']:<11} | {s['email']}")
    print("-" * 80)


def search_supplier_ui():
    kw = input("Search (Name or ID): ").strip()
    results = supplier_service.search_supplier(kw)
    if not results: print("📭 No matching suppliers."); return
    print("\nID  | Name                | Contact       | Phone       | Email")
    print("-" * 80)
    for s in results:
        print(f"{s['supplier_id']:<3} | {s['supplier_name']:<19} | {s['contact_person']:<13} | {s['phone']:<11} | {s['email']}")


def update_supplier_ui():
    try: sid = int(input("Supplier ID to update: ").strip())
    except ValueError: print("❌ ID must be a number."); return
    fields = {}
    for label, key in [("Name", "supplier_name"), ("Contact", "contact_person"),
                       ("Phone", "phone"), ("Email", "email"), ("Address", "address")]:
        v = input(f"New {label} (Enter to skip): ").strip()
        if v: fields[key] = v
    sup, err = supplier_service.update_supplier(sid, **fields)
    print(f"❌ {err}" if err else f"✅ Supplier updated: {sup}")


def delete_supplier_ui():
    try: sid = int(input("Supplier ID to delete: ").strip())
    except ValueError: print("❌ ID must be a number."); return
    ok, msg = supplier_service.delete_supplier(sid)
    print(f"✅ {msg}" if ok else f"❌ {msg}")


# ==========================================
# PRODUCT MANAGEMENT
# ==========================================
def product_menu():
    while True:
        print("""
------------ PRODUCT MANAGEMENT ------------
1. Add Product
2. View All Products
3. Search Product
4. Update Product
5. Delete Product
6. Back to Main Menu
---------------------------------------------
""")
        choice = input("Enter choice (1-6): ").strip()
        if choice == "1": add_product_ui()
        elif choice == "2": view_products_ui()
        elif choice == "3": search_product_ui()
        elif choice == "4": update_product_ui()
        elif choice == "5": delete_product_ui()
        elif choice == "6": break
        else: print("❌ Invalid choice.")


def add_product_ui():
    name = input("Product Name: ").strip()
    if not name: print("❌ Name cannot be empty."); return
    try:
        cid = int(input("Category ID: ").strip())
        sid = int(input("Supplier ID: ").strip())
        pp = float(input("Purchase Price: ").strip())
        sp = float(input("Selling Price: ").strip())
        qty = int(input("Quantity: ").strip())
        rl = int(input("Reorder Level: ").strip())
    except ValueError: print("❌ Invalid numeric input."); return
    prod, err = product_service.add_product(name, cid, sid, pp, sp, qty, rl)
    print(f"❌ {err}" if err else f"✅ Product added: ID={prod['product_id']}, Name={prod['product_name']}")


def view_products_ui():
    prods = product_service.list_products()
    if not prods: print("📭 No products found."); return
    print("\nID  | Name                | CatID | SupID | PurPrice | SellPrice | Qty | Reorder")
    print("-" * 95)
    for p in prods:
        print(f"{p['product_id']:<3} | {p['product_name']:<19} | {p['category_id']:<5} | {p['supplier_id']:<5} | "
              f"{p['purchase_price']:<8} | {p['selling_price']:<9} | {p['quantity']:<3} | {p['reorder_level']}")
    print("-" * 95)


def search_product_ui():
    kw = input("Search (Name or ID): ").strip()
    results = product_service.search_product(kw)
    if not results: print("📭 No matching products."); return
    print("\nID  | Name                | CatID | SupID | PurPrice | SellPrice | Qty | Reorder")
    print("-" * 95)
    for p in results:
        print(f"{p['product_id']:<3} | {p['product_name']:<19} | {p['category_id']:<5} | {p['supplier_id']:<5} | "
              f"{p['purchase_price']:<8} | {p['selling_price']:<9} | {p['quantity']:<3} | {p['reorder_level']}")


def update_product_ui():
    try: pid = int(input("Product ID to update: ").strip())
    except ValueError: print("❌ ID must be a number."); return
    fields = {}
    v = input("New Name (Enter to skip): ").strip()
    if v: fields["product_name"] = v
    v = input("New Category ID (Enter to skip): ").strip()
    if v:
        try: fields["category_id"] = int(v)
        except ValueError: print("❌ Category ID must be number.")
    v = input("New Supplier ID (Enter to skip): ").strip()
    if v:
        try: fields["supplier_id"] = int(v)
        except ValueError: print("❌ Supplier ID must be number.")
    v = input("New Purchase Price (Enter to skip): ").strip()
    if v:
        try: fields["purchase_price"] = float(v)
        except ValueError: print("❌ Price must be number.")
    v = input("New Selling Price (Enter to skip): ").strip()
    if v:
        try: fields["selling_price"] = float(v)
        except ValueError: print("❌ Price must be number.")
    v = input("New Quantity (Enter to skip): ").strip()
    if v:
        try: fields["quantity"] = int(v)
        except ValueError: print("❌ Quantity must be number.")
    v = input("New Reorder Level (Enter to skip): ").strip()
    if v:
        try: fields["reorder_level"] = int(v)
        except ValueError: print("❌ Reorder level must be number.")
    prod, err = product_service.update_product(pid, **fields)
    print(f"❌ {err}" if err else f"✅ Product updated: {prod}")


def delete_product_ui():
    try: pid = int(input("Product ID to delete: ").strip())
    except ValueError: print("❌ ID must be a number."); return
    ok, msg = product_service.delete_product(pid)
    print(f"✅ {msg}" if ok else f"❌ {msg}")


# ==========================================
# PURCHASE MANAGEMENT
# ==========================================
def purchase_menu():
    while True:
        print("""
------------ PURCHASE MANAGEMENT ------------
1. Create Purchase
2. View Purchase History
3. Back to Main Menu
---------------------------------------------
""")
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1": create_purchase_ui()
        elif choice == "2": view_purchase_history_ui()
        elif choice == "3": break
        else: print("❌ Invalid choice.")


def create_purchase_ui():
    try: sid = int(input("Supplier ID: ").strip())
    except ValueError: print("❌ Supplier ID must be number."); return
    items = []
    while True:
        print("\n--- Add Item (press Enter on Product ID to finish) ---")
        pid_str = input("Product ID: ").strip()
        if pid_str == "": break
        try:
            pid = int(pid_str)
            qty = int(input("Quantity: ").strip())
            cost = float(input("Unit Cost: ").strip())
        except ValueError: print("❌ Invalid number."); continue
        items.append({"product_id": pid, "quantity": qty, "unit_cost": cost})
        print(f"✅ Item added: Product {pid}, Qty {qty}, Cost {cost}")
    pur, err = purchase_service.create_purchase(sid, items)
    if err: print(f"❌ {err}")
    else:
        print(f"\n✅ Purchase created: ID={pur['purchase_id']}, Total=Rs. {pur['total_amount']}")
        print("   Stock updated and IN movements recorded.")


def view_purchase_history_ui():
    history = purchase_service.purchase_history()
    if not history: print("📭 No purchases found."); return
    for pur in history:
        print("\n" + "=" * 60)
        print(f"Purchase #{pur['purchase_id']} | Supplier: {pur['supplier_name']}")
        print(f"Date: {pur['purchase_date']} | Status: {pur['status']}")
        print("-" * 60)
        for it in pur["items"]:
            print(f"  {it['product_name']:<25} Qty: {it['quantity']:<5} "
                  f"Unit: {it['unit_cost']:<10} Subtotal: {it['subtotal']}")
        print(f"  TOTAL: Rs. {pur['total_amount']}")
        print("=" * 60)


# ==========================================
# SALES MANAGEMENT
# ==========================================
def sales_menu():
    while True:
        print("""
------------ SALES MANAGEMENT ------------
1. Create Sale
2. View Sales History
3. View Sale Receipt
4. Back to Main Menu
------------------------------------------
""")
        choice = input("Enter choice (1-4): ").strip()
        if choice == "1": create_sale_ui()
        elif choice == "2": view_sales_history_ui()
        elif choice == "3": view_sale_receipt_ui()
        elif choice == "4": break
        else: print("❌ Invalid choice.")


def create_sale_ui():
    customer = input("Customer Name: ").strip()
    if not customer: print("❌ Customer name cannot be empty."); return
    items = []
    while True:
        print("\n--- Add Item (press Enter on Product ID to finish) ---")
        pid_str = input("Product ID: ").strip()
        if pid_str == "": break
        try:
            pid = int(pid_str)
            qty = int(input("Quantity: ").strip())
            price = float(input("Unit Price: ").strip())
        except ValueError: print("❌ Invalid number."); continue
        items.append({"product_id": pid, "quantity": qty, "unit_price": price})
        print(f"✅ Item added: Product {pid}, Qty {qty}, Price {price}")
    sale, err = sales_service.create_sale(customer, items)
    if err: print(f"❌ {err}")
    else:
        print(f"\n✅ Sale created: ID={sale['sale_id']}, Total=Rs. {sale['total_amount']}")
        print("   Stock deducted and OUT movements recorded.")
        receipt = sales_service.sale_receipt(sale["sale_id"])
        print_receipt(receipt)


def print_receipt(receipt):
    print("\n" + "=" * 60)
    print("                    SALE RECEIPT")
    print("=" * 60)
    print(f"Sale ID:       {receipt['sale_id']}")
    print(f"Customer:      {receipt['customer_name']}")
    print(f"Date:          {receipt['sale_date']}")
    print("-" * 60)
    print(f"{'Product':<25} {'Qty':<6} {'Unit Price':<12} {'Subtotal'}")
    print("-" * 60)
    for it in receipt["items"]:
        print(f"{it['product_name']:<25} {it['quantity']:<6} {it['unit_price']:<12} {it['subtotal']}")
    print("-" * 60)
    print(f"{'TOTAL:':<45} Rs. {receipt['total_amount']}")
    print("=" * 60)


def view_sales_history_ui():
    sales = sales_service.sales_history()
    if not sales: print("📭 No sales found."); return
    print("\nID  | Customer            | Date                | Total")
    print("-" * 75)
    for s in sales:
        print(f"{s['sale_id']:<3} | {s['customer_name']:<19} | {s['sale_date']:<19} | Rs. {s['total_amount']}")
    print("-" * 75)


def view_sale_receipt_ui():
    try: sid = int(input("Sale ID: ").strip())
    except ValueError: print("❌ Sale ID must be number."); return
    receipt = sales_service.sale_receipt(sid)
    if not receipt: print("📭 Sale not found."); return
    print_receipt(receipt)


# ==========================================
# STOCK MANAGEMENT
# ==========================================
def stock_menu():
    while True:
        print("""
------------ STOCK MANAGEMENT ------------
1. View Current Stock
2. Adjust Stock (Manual)
3. Low Stock Products
4. Out of Stock Products
5. Movement History (All)
6. Movement History (by Product)
7. Back to Main Menu
------------------------------------------
""")
        choice = input("Enter choice (1-7): ").strip()
        if choice == "1": view_stock_ui()
        elif choice == "2": adjust_stock_ui()
        elif choice == "3": view_low_stock_ui()
        elif choice == "4": view_out_of_stock_ui()
        elif choice == "5": view_all_movements_ui()
        elif choice == "6": view_product_movements_ui()
        elif choice == "7": break
        else: print("❌ Invalid choice.")


def view_stock_ui():
    stock = stock_service.current_stock_view()
    if not stock: print("📭 No products found."); return
    print("\nID  | Product             | Category       | Supplier      | Qty | Reorder | Status")
    print("-" * 100)
    for s in stock:
        print(f"{s['product_id']:<3} | {s['product_name']:<19} | {s['category_name']:<14} | "
              f"{s['supplier_name']:<13} | {s['quantity']:<3} | {s['reorder_level']:<7} | {s['status']}")
    print("-" * 100)


def adjust_stock_ui():
    try:
        pid = int(input("Product ID: ").strip())
        new_qty = int(input("New Quantity: ").strip())
    except ValueError: print("❌ Invalid number."); return
    if new_qty < 0: print("❌ Quantity cannot be negative."); return
    reason = input("Reason: ").strip()
    if not reason: print("❌ Reason is required."); return
    prod = stock_service.adjust_stock(pid, new_qty, reason)
    if not prod: print(f"❌ Product ID {pid} not found.")
    else: print(f"✅ Stock adjusted: {prod['product_name']} → {prod['quantity']}")


def view_low_stock_ui():
    low = stock_service.low_stock_products()
    if not low: print("✅ No low-stock products."); return
    print("\n⚠️  LOW STOCK PRODUCTS")
    print("\nID  | Product             | Qty | Reorder Level")
    print("-" * 55)
    for p in low:
        print(f"{p['product_id']:<3} | {p['product_name']:<19} | {p['quantity']:<3} | {p['reorder_level']}")
    print("-" * 55)


def view_out_of_stock_ui():
    out = stock_service.out_of_stock_products()
    if not out: print("✅ No out-of-stock products."); return
    print("\n❌ OUT OF STOCK PRODUCTS")
    print("\nID  | Product             | Reorder Level")
    print("-" * 50)
    for p in out:
        print(f"{p['product_id']:<3} | {p['product_name']:<19} | {p['reorder_level']}")
    print("-" * 50)


def view_all_movements_ui():
    movements = stock_service.list_movements()
    if not movements: print("📭 No stock movements recorded."); return
    products = {p["product_id"]: p["product_name"] for p in data_service.load_data("products")}
    print("\nID  | Product             | Type       | Qty  | Ref | Date                | Reason")
    print("-" * 100)
    for m in movements:
        pname = products.get(m["product_id"], "Unknown")
        print(f"{m['movement_id']:<3} | {pname:<19} | {m['movement_type']:<10} | "
              f"{m['quantity']:<4} | {str(m['reference_id']):<3} | {m['movement_date']:<19} | {m['reason']}")
    print("-" * 100)


def view_product_movements_ui():
    try: pid = int(input("Product ID: ").strip())
    except ValueError: print("❌ Invalid ID."); return
    movements = stock_service.movements_for_product(pid)
    if not movements: print(f"📭 No movements for Product ID {pid}."); return
    prod = data_service.find_by_id("products", "product_id", pid)
    pname = prod["product_name"] if prod else "Unknown"
    print(f"\n📋 Movement history for: {pname}")
    print("\nID  | Type       | Qty  | Ref | Date                | Reason")
    print("-" * 80)
    for m in movements:
        print(f"{m['movement_id']:<3} | {m['movement_type']:<10} | {m['quantity']:<4} | "
              f"{str(m['reference_id']):<3} | {m['movement_date']:<19} | {m['reason']}")
    print("-" * 80)


# ==========================================
# RELATIONSHIP REPORTS (MODULE 7)
# ==========================================
def relationship_reports_menu():
    while True:
        print("""
-------- RELATIONSHIP REPORTS --------
1. Product + Category + Supplier
2. Purchase + Supplier + Items + Products
3. Sale + Sale Items + Products
4. Product + Stock Movements
5. Products in a Category
6. Products by Supplier
7. Purchases for a Supplier
8. Items in a Sale
9. Transactions for a Product
10. Back to Main Menu
--------------------------------------
""")
        choice = input("Enter choice (1-10): ").strip()
        if choice == "1": report_product_category_supplier_ui()
        elif choice == "2": report_purchase_full_ui()
        elif choice == "3": report_sale_full_ui()
        elif choice == "4": report_product_movements_ui()
        elif choice == "5": demo_products_in_category_ui()
        elif choice == "6": demo_products_by_supplier_ui()
        elif choice == "7": demo_purchases_for_supplier_ui()
        elif choice == "8": demo_items_in_sale_ui()
        elif choice == "9": demo_transactions_for_product_ui()
        elif choice == "10": break
        else: print("❌ Invalid choice.")


def report_product_category_supplier_ui():
    rows = report_service.product_category_supplier_report()
    if not rows: print("📭 No products found."); return
    print("\nID  | Product             | Category       | Supplier      | PurPrice | SellPrice | Qty")
    print("-" * 100)
    for r in rows:
        print(f"{r['product_id']:<3} | {r['product_name']:<19} | {r['category_name']:<14} | "
              f"{r['supplier_name']:<13} | {r['purchase_price']:<8} | {r['selling_price']:<9} | {r['quantity']}")
    print("-" * 100)


def report_purchase_full_ui():
    rows = report_service.purchase_supplier_items_report()
    if not rows: print("📭 No purchases found."); return
    for r in rows:
        print("\n" + "=" * 60)
        print(f"Purchase #{r['purchase_id']} | Supplier: {r['supplier_name']}")
        print(f"Date: {r['purchase_date']} | Status: {r['status']}")
        print("-" * 60)
        for it in r["items"]:
            print(f"  {it['product_name']:<25} Qty: {it['quantity']:<5} "
                  f"Unit: {it['unit_cost']:<10} Subtotal: {it['subtotal']}")
        print(f"  TOTAL: Rs. {r['total_amount']}")
        print("=" * 60)


def report_sale_full_ui():
    rows = report_service.sale_items_products_report()
    if not rows: print("📭 No sales found."); return
    for r in rows:
        print("\n" + "=" * 60)
        print(f"Sale #{r['sale_id']} | Customer: {r['customer_name']}")
        print(f"Date: {r['sale_date']}")
        print("-" * 60)
        for it in r["items"]:
            print(f"  {it['product_name']:<25} Qty: {it['quantity']:<5} "
                  f"Price: {it['unit_price']:<10} Subtotal: {it['subtotal']}")
        print(f"  TOTAL: Rs. {r['total_amount']}")
        print("=" * 60)


def report_product_movements_ui():
    rows = report_service.product_stock_movements_report()
    if not rows: print("📭 No movements found."); return
    print("\nProduct             | Type       | Qty  | Date                | Reason")
    print("-" * 90)
    for r in rows:
        print(f"{r['product_name']:<19} | {r['movement_type']:<10} | {r['quantity']:<4} | "
              f"{r['movement_date']:<19} | {r['reason']}")
    print("-" * 90)


def demo_products_in_category_ui():
    try: cid = int(input("Category ID: ").strip())
    except ValueError: print("❌ Invalid ID."); return
    rows = report_service.products_in_category(cid)
    if not rows: print("📭 No products in this category."); return
    print(f"\nProducts in Category ID {cid}:")
    print("\nID  | Product             | Category")
    print("-" * 50)
    for r in rows:
        print(f"{r['product_id']:<3} | {r['product_name']:<19} | {r['category_name']}")
    print("-" * 50)


def demo_products_by_supplier_ui():
    try: sid = int(input("Supplier ID: ").strip())
    except ValueError: print("❌ Invalid ID."); return
    rows = report_service.products_by_supplier(sid)
    if not rows: print("📭 No products from this supplier."); return
    print(f"\nProducts by Supplier ID {sid}:")
    print("\nID  | Product             | Supplier")
    print("-" * 50)
    for r in rows:
        print(f"{r['product_id']:<3} | {r['product_name']:<19} | {r['supplier_name']}")
    print("-" * 50)


def demo_purchases_for_supplier_ui():
    try: sid = int(input("Supplier ID: ").strip())
    except ValueError: print("❌ Invalid ID."); return
    rows = report_service.purchases_for_supplier(sid)
    if not rows: print("📭 No purchases for this supplier."); return
    print(f"\nPurchases for Supplier ID {sid}:")
    print("\nID  | Date                | Total        | Status")
    print("-" * 70)
    for r in rows:
        print(f"{r['purchase_id']:<3} | {r['purchase_date']:<19} | {r['total_amount']:<12} | {r['status']}")
    print("-" * 70)


def demo_items_in_sale_ui():
    try: sid = int(input("Sale ID: ").strip())
    except ValueError: print("❌ Invalid ID."); return
    rows = report_service.items_in_sale(sid)
    if not rows: print("📭 No items in this sale."); return
    print(f"\nItems in Sale ID {sid}:")
    print("\nProduct             | Qty  | Unit Price   | Subtotal")
    print("-" * 60)
    for r in rows:
        print(f"{r['product_name']:<19} | {r['quantity']:<4} | {r['unit_price']:<12} | {r['subtotal']}")
    print("-" * 60)


def demo_transactions_for_product_ui():
    try: pid = int(input("Product ID: ").strip())
    except ValueError: print("❌ Invalid ID."); return
    txns = report_service.transactions_for_product(pid)
    print(f"\nTransactions for Product ID {pid}:")
    print(f"  Purchase Items: {len(txns['purchase_items'])}")
    print(f"  Sale Items:     {len(txns['sale_items'])}")
    print(f"  Stock Movements:{len(txns['stock_movements'])}")
    if txns["purchase_items"]:
        print("\n-- Purchase Items --")
        for pi in txns["purchase_items"]:
            print(f"  Purchase #{pi['purchase_id']} | Qty: {pi['quantity']} | Cost: {pi['unit_cost']}")
    if txns["sale_items"]:
        print("\n-- Sale Items --")
        for si in txns["sale_items"]:
            print(f"  Sale #{si['sale_id']} | Qty: {si['quantity']} | Price: {si['unit_price']}")
    if txns["stock_movements"]:
        print("\n-- Stock Movements --")
        for m in txns["stock_movements"]:
            print(f"  {m['movement_type']:<10} | Qty: {m['quantity']:<4} | {m['movement_date']} | {m['reason']}")


# ==========================================
# FILTERING AND SORTING (MODULE 8)
# ==========================================
def filtering_sorting_menu():
    while True:
        print("""
-------- FILTERING AND SORTING --------
1. Filter Products (Category / Supplier / Price / Stock)
2. Sort Products
3. Filter Purchases
4. Sort Purchases
5. Filter Sales
6. Sort Sales
7. Filter Stock Movements
8. Back to Main Menu
--------------------------------------
""")
        choice = input("Enter choice (1-8): ").strip()
        if choice == "1": filter_products_ui()
        elif choice == "2": sort_products_ui()
        elif choice == "3": filter_purchases_ui()
        elif choice == "4": sort_purchases_ui()
        elif choice == "5": filter_sales_ui()
        elif choice == "6": sort_sales_ui()
        elif choice == "7": filter_movements_ui()
        elif choice == "8": break
        else: print("❌ Invalid choice.")


def filter_products_ui():
    cid_str = input("Category ID (Enter to skip): ").strip()
    sid_str = input("Supplier ID (Enter to skip): ").strip()
    min_str = input("Min Selling Price (Enter to skip): ").strip()
    max_str = input("Max Selling Price (Enter to skip): ").strip()
    print("Stock Status: 1=available, 2=low, 3=out, Enter=skip")
    st = input("Choose (1/2/3/Enter): ").strip()
    stock_status = {"1": "available", "2": "low", "3": "out"}.get(st, None)
    try:
        cid = int(cid_str) if cid_str else None
        sid = int(sid_str) if sid_str else None
        min_p = float(min_str) if min_str else None
        max_p = float(max_str) if max_str else None
    except ValueError: print("❌ Invalid input."); return
    rows = filter_service.filter_products(cid, sid, min_p, max_p, stock_status)
    if not rows: print("📭 No products matched."); return
    print("\nID  | Product             | SellPrice | Qty | Reorder")
    print("-" * 60)
    for p in rows:
        print(f"{p['product_id']:<3} | {p['product_name']:<19} | {p['selling_price']:<9} | {p['quantity']:<3} | {p['reorder_level']}")
    print("-" * 60)


def sort_products_ui():
    print("Sort by: 1=Name, 2=Selling Price, 3=Quantity, 4=Purchase Price")
    sb = input("Choose (1-4): ").strip()
    sort_by = {"1": "name", "2": "selling_price", "3": "quantity", "4": "purchase_price"}.get(sb, "name")
    od = input("Order: 1=Ascending, 2=Descending: ").strip()
    reverse = (od == "2")
    rows = filter_service.sort_products(data_service.load_data("products"), sort_by, reverse)
    if not rows: print("📭 No products found."); return
    print(f"\nSorted by {sort_by} ({'desc' if reverse else 'asc'})")
    print("\nID  | Product             | SellPrice | Qty")
    print("-" * 55)
    for p in rows:
        print(f"{p['product_id']:<3} | {p['product_name']:<19} | {p['selling_price']:<9} | {p['quantity']}")
    print("-" * 55)


def filter_purchases_ui():
    sid_str = input("Supplier ID (Enter to skip): ").strip()
    pid_str = input("Product ID (Enter to skip): ").strip()
    df = input("Date From (YYYY-MM-DD, Enter to skip): ").strip() or None
    dt = input("Date To (YYYY-MM-DD, Enter to skip): ").strip() or None
    try:
        sid = int(sid_str) if sid_str else None
        pid = int(pid_str) if pid_str else None
    except ValueError: print("❌ Invalid ID."); return
    rows = filter_service.filter_purchases(sid, pid, df, dt)
    if not rows: print("📭 No purchases matched."); return
    print("\nID  | Date                | Supplier | Total        | Status")
    print("-" * 70)
    for p in rows:
        print(f"{p['purchase_id']:<3} | {p['purchase_date']:<19} | {p['supplier_id']:<8} | {p['total_amount']:<12} | {p['status']}")
    print("-" * 70)


def sort_purchases_ui():
    print("Sort by: 1=Date, 2=Total Amount")
    sb = input("Choose (1/2): ").strip()
    sort_by = {"1": "date", "2": "total"}.get(sb, "date")
    od = input("Order: 1=Ascending, 2=Descending: ").strip()
    reverse = (od == "2")
    rows = filter_service.sort_purchases(data_service.load_data("purchases"), sort_by, reverse)
    if not rows: print("📭 No purchases found."); return
    print(f"\nSorted by {sort_by} ({'desc' if reverse else 'asc'})")
    print("\nID  | Date                | Total")
    print("-" * 50)
    for p in rows:
        print(f"{p['purchase_id']:<3} | {p['purchase_date']:<19} | {p['total_amount']}")
    print("-" * 50)


def filter_sales_ui():
    pid_str = input("Product ID (Enter to skip): ").strip()
    df = input("Date From (YYYY-MM-DD, Enter to skip): ").strip() or None
    dt = input("Date To (YYYY-MM-DD, Enter to skip): ").strip() or None
    try:
        pid = int(pid_str) if pid_str else None
    except ValueError: print("❌ Invalid ID."); return
    rows = filter_service.filter_sales(pid, df, dt)
    if not rows: print("📭 No sales matched."); return
    print("\nID  | Customer            | Date                | Total")
    print("-" * 70)
    for s in rows:
        print(f"{s['sale_id']:<3} | {s['customer_name']:<19} | {s['sale_date']:<19} | {s['total_amount']}")
    print("-" * 70)


def sort_sales_ui():
    print("Sort by: 1=Date, 2=Total Amount")
    sb = input("Choose (1/2): ").strip()
    sort_by = {"1": "date", "2": "total"}.get(sb, "date")
    od = input("Order: 1=Ascending, 2=Descending: ").strip()
    reverse = (od == "2")
    rows = filter_service.sort_sales(data_service.load_data("sales"), sort_by, reverse)
    if not rows: print("📭 No sales found."); return
    print(f"\nSorted by {sort_by} ({'desc' if reverse else 'asc'})")
    print("\nID  | Customer            | Date                | Total")
    print("-" * 70)
    for s in rows:
        print(f"{s['sale_id']:<3} | {s['customer_name']:<19} | {s['sale_date']:<19} | {s['total_amount']}")
    print("-" * 70)


def filter_movements_ui():
    print("Type: 1=IN, 2=OUT, 3=ADJUSTMENT, Enter=all")
    t = input("Choose: ").strip()
    mtype = {"1": "IN", "2": "OUT", "3": "ADJUSTMENT"}.get(t, None)
    pid_str = input("Product ID (Enter to skip): ").strip()
    df = input("Date From (YYYY-MM-DD, Enter to skip): ").strip() or None
    dt = input("Date To (YYYY-MM-DD, Enter to skip): ").strip() or None
    try:
        pid = int(pid_str) if pid_str else None
    except ValueError: print("❌ Invalid ID."); return
    rows = filter_service.filter_movements(mtype, pid, df, dt)
    if not rows: print("📭 No movements matched."); return
    print("\nID  | ProductID | Type       | Qty  | Date                | Reason")
    print("-" * 80)
    for m in rows:
        print(f"{m['movement_id']:<3} | {m['product_id']:<9} | {m['movement_type']:<10} | "
              f"{m['quantity']:<4} | {m['movement_date']:<19} | {m['reason']}")
    print("-" * 80)


# ==========================================
# REPORTS & ANALYTICS (MODULE 9)
# ==========================================
def reports_analytics_menu():
    while True:
        print("""
-------- REPORTS AND ANALYTICS --------
1. Inventory Report
2. Supplier Report
3. Sales Report
4. Purchase Report
5. Back to Main Menu
---------------------------------------
""")
        choice = input("Enter choice (1-5): ").strip()
        if choice == "1": inventory_report_ui()
        elif choice == "2": supplier_report_ui()
        elif choice == "3": sales_report_ui()
        elif choice == "4": purchase_report_ui()
        elif choice == "5": break
        else: print("❌ Invalid choice.")


def inventory_report_ui():
    r = report_service.inventory_report()
    print("\n" + "=" * 60)
    print("               INVENTORY REPORT")
    print("=" * 60)
    print(f"Total Products:            {r['total_products']}")
    print(f"Total Categories:          {r['total_categories']}")
    print(f"Total Stock Quantity:      {r['total_stock']}")
    print(f"Total Purchase Value:      Rs. {r['total_purchase_value']}")
    print(f"Potential Selling Value:   Rs. {r['total_selling_value']}")

    print("\n-- Low Stock Products --")
    if not r["low_stock"]:
        print("  (none)")
    else:
        for p in r["low_stock"]:
            print(f"  {p['product_name']:<25} Qty: {p['quantity']} (Reorder: {p['reorder_level']})")

    print("\n-- Out of Stock Products --")
    if not r["out_of_stock"]:
        print("  (none)")
    else:
        for p in r["out_of_stock"]:
            print(f"  {p['product_name']}")

    if r["highest_priced"]:
        hp = r["highest_priced"]
        print(f"\nHighest Priced: {hp['product_name']} — Rs. {hp['selling_price']}")
    if r["lowest_priced"]:
        lp = r["lowest_priced"]
        print(f"Lowest Priced:  {lp['product_name']} — Rs. {lp['selling_price']}")
    print("=" * 60)


def supplier_report_ui():
    r = report_service.supplier_report()
    print("\n" + "=" * 60)
    print("               SUPPLIER REPORT")
    print("=" * 60)
    print(f"Total Suppliers: {r['total_suppliers']}")
    print("\nSupplier Stats:")
    print("ID  | Supplier            | Products | Purchases | Purchase Value")
    print("-" * 70)
    for s in r["supplier_stats"]:
        print(f"{s['supplier_id']:<3} | {s['supplier_name']:<19} | {s['products_count']:<8} | "
              f"{s['purchases_count']:<9} | Rs. {s['total_purchase_value']}")
    print("-" * 70)
    if r["highest_value_supplier"]:
        h = r["highest_value_supplier"]
        print(f"\nHighest Purchase Value Supplier: {h['supplier_name']} — Rs. {h['total_purchase_value']}")
    print("=" * 60)


def sales_report_ui():
    r = report_service.sales_report()
    print("\n" + "=" * 60)
    print("                 SALES REPORT")
    print("=" * 60)
    print(f"Total Sales Transactions:  {r['total_sales']}")
    print(f"Total Sales Revenue:       Rs. {r['total_revenue']}")
    print(f"Total Products Sold:       {r['total_products_sold']}")
    if r["best_selling_product"]:
        b = r["best_selling_product"]
        print(f"Best-Selling Product:      {b['product_name']} ({b['quantity_sold']} sold)")
    if r["highest_value_sale"]:
        h = r["highest_value_sale"]
        print(f"Highest-Value Sale:        Sale #{h['sale_id']} — Rs. {h['total_amount']}")

    print("\nSales by Date:")
    if not r["sales_by_date"]:
        print("  (none)")
    else:
        for day, amt in sorted(r["sales_by_date"].items()):
            print(f"  {day}: Rs. {amt}")
    print("=" * 60)


def purchase_report_ui():
    r = report_service.purchase_report()
    print("\n" + "=" * 60)
    print("                PURCHASE REPORT")
    print("=" * 60)
    print(f"Total Purchase Transactions: {r['total_purchases']}")
    print(f"Total Purchase Expenditure:  Rs. {r['total_expenditure']}")
    if r["most_purchased_product"]:
        m = r["most_purchased_product"]
        print(f"Most Purchased Product:      {m['product_name']} ({m['quantity_purchased']} units)")
    print("\nPurchases by Supplier:")
    if not r["purchases_by_supplier"]:
        print("  (none)")
    else:
        for name, amt in sorted(r["purchases_by_supplier"].items()):
            print(f"  {name}: Rs. {amt}")
    print("=" * 60)


# ==========================================
# MAIN
# ==========================================
def main():
    for entity in data_service.FILES:
        data_service.load_data(entity)

    while True:
        print(MENU)
        try:
            choice = input("Enter your choice (1-10): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 Exiting...")
            break

        if choice == "1": category_menu()
        elif choice == "2": supplier_menu()
        elif choice == "3": product_menu()
        elif choice == "4": purchase_menu()
        elif choice == "5": sales_menu()
        elif choice == "6": stock_menu()
        elif choice == "7": relationship_reports_menu()
        elif choice == "8": filtering_sorting_menu()
        elif choice == "9": reports_analytics_menu()
        elif choice == "10":
            print("\n👋 Thank you for using Inventory Management System. Goodbye!")
            break
        else:
            print("\n❌ Invalid choice. Please enter 1-10.\n")


if __name__ == "__main__":
    main()