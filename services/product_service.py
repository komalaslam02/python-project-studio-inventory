# services/product_service.py

from services import data_service

ENTITY = "products"
ID_FIELD = "product_id"


def list_products():
    return data_service.load_data(ENTITY)


def category_exists(category_id):
    return data_service.find_by_id("categories", "category_id", category_id) is not None


def supplier_exists(supplier_id):
    return data_service.find_by_id("suppliers", "supplier_id", supplier_id) is not None


def add_product(product_name, category_id, supplier_id, purchase_price,
                selling_price, quantity, reorder_level):
    products = list_products()

    # Duplicate name check
    if any(p["product_name"].lower() == product_name.lower() for p in products):
        return None, "Product with this name already exists."

    # FK validation
    if not category_exists(category_id):
        return None, f"Category ID {category_id} does not exist."
    if not supplier_exists(supplier_id):
        return None, f"Supplier ID {supplier_id} does not exist."

    # Price & quantity validation
    if purchase_price < 0 or selling_price < 0:
        return None, "Prices cannot be negative."
    if quantity < 0:
        return None, "Quantity cannot be negative."
    if reorder_level < 0:
        return None, "Reorder level cannot be negative."

    new_id = data_service.next_id(ENTITY, ID_FIELD)
    new_product = {
        "product_id": new_id,
        "product_name": product_name,
        "category_id": category_id,
        "supplier_id": supplier_id,
        "purchase_price": purchase_price,
        "selling_price": selling_price,
        "quantity": quantity,
        "reorder_level": reorder_level,
        "created_at": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    products.append(new_product)
    data_service.save_data(ENTITY, products)
    return new_product, None


def search_product(keyword):
    products = list_products()
    keyword = str(keyword).lower().strip()
    results = []
    for p in products:
        if (keyword in p["product_name"].lower()) or (str(p["product_id"]) == keyword):
            results.append(p)
    return results


def update_product(product_id, **fields):
    products = list_products()
    for p in products:
        if p["product_id"] == product_id:
            # Validate FK if being changed
            if "category_id" in fields and fields["category_id"] is not None:
                if not category_exists(fields["category_id"]):
                    return None, f"Category ID {fields['category_id']} does not exist."
            if "supplier_id" in fields and fields["supplier_id"] is not None:
                if not supplier_exists(fields["supplier_id"]):
                    return None, f"Supplier ID {fields['supplier_id']} does not exist."

            for key in ("purchase_price", "selling_price", "quantity", "reorder_level"):
                if fields.get(key) is not None and fields[key] < 0:
                    return None, f"{key} cannot be negative."
            name = fields.get("product_name")
            if name and any(o["product_name"].lower() == name.lower() and o is not p for o in products):
                return None, "Product with this name already exists."

            for key, value in fields.items():
                if value is not None:
                    p[key] = value
            data_service.save_data(ENTITY, products)
            return p, None
    return None, "Product not found."


def delete_product(product_id):
    products = list_products()

    target = None
    for p in products:
        if p["product_id"] == product_id:
            target = p
            break
    if not target:
        return False, "Product not found."

    # Transaction history check
    purchase_items = data_service.load_data("purchase_items")
    sale_items = data_service.load_data("sale_items")
    movements = data_service.load_data("stock_movements")

    if any(pi.get("product_id") == product_id for pi in purchase_items):
        return False, "Cannot delete: product has purchase history."
    if any(si.get("product_id") == product_id for si in sale_items):
        return False, "Cannot delete: product has sales history."
    if any(m.get("product_id") == product_id for m in movements):
        return False, "Cannot delete: product has stock movement history."

    products = [p for p in products if p["product_id"] != product_id]
    data_service.save_data(ENTITY, products)
    return True, f"Product '{target['product_name']}' deleted successfully."