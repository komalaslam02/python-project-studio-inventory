# services/supplier_service.py

from services import data_service

ENTITY = "suppliers"
ID_FIELD = "supplier_id"


def list_suppliers():
    return data_service.load_data(ENTITY)


def add_supplier(name, contact_person, phone, email, address):
    suppliers = list_suppliers()

    if any(s["supplier_name"].lower() == name.lower() for s in suppliers):
        return None, "Supplier with this name already exists."

    new_id = data_service.next_id(ENTITY, ID_FIELD)
    new_supplier = {
        "supplier_id": new_id,
        "supplier_name": name,
        "contact_person": contact_person,
        "phone": phone,
        "email": email,
        "address": address,
    }
    suppliers.append(new_supplier)
    data_service.save_data(ENTITY, suppliers)
    return new_supplier, None


def search_supplier(keyword):
    suppliers = list_suppliers()
    keyword = str(keyword).lower().strip()
    results = []
    for s in suppliers:
        if (keyword in s["supplier_name"].lower()) or (str(s["supplier_id"]) == keyword):
            results.append(s)
    return results


def update_supplier(supplier_id, **fields):
    suppliers = list_suppliers()
    for s in suppliers:
        if s["supplier_id"] == supplier_id:
            name = fields.get("supplier_name")
            if name and any(o["supplier_name"].lower() == name.lower() and o is not s for o in suppliers):
                return None, "Supplier with this name already exists."
            for key, value in fields.items():
                if value is not None:
                    s[key] = value
            data_service.save_data(ENTITY, suppliers)
            return s, None
    return None, "Supplier not found."


def delete_supplier(supplier_id):
    suppliers = list_suppliers()

    target = None
    for s in suppliers:
        if s["supplier_id"] == supplier_id:
            target = s
            break
    if not target:
        return False, "Supplier not found."

    # Check: koi product ya purchase is supplier se linked hai?
    products = data_service.load_data("products")
    purchases = data_service.load_data("purchases")

    if any(p.get("supplier_id") == supplier_id for p in products):
        return False, "Cannot delete: products are linked to this supplier."
    if any(p.get("supplier_id") == supplier_id for p in purchases):
        return False, "Cannot delete: purchases are linked to this supplier."

    suppliers = [s for s in suppliers if s["supplier_id"] != supplier_id]
    data_service.save_data(ENTITY, suppliers)
    return True, f"Supplier '{target['supplier_name']}' deleted successfully."