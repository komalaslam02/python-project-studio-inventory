# services/category_service.py

from services import data_service

ENTITY = "categories"
ID_FIELD = "category_id"


def list_categories():
    """Saari categories return karo."""
    return data_service.load_data(ENTITY)


def add_category(category_name, description):
    """Nayi category add karo."""
    categories = list_categories()

    # Duplicate name check
    if any(c["category_name"].lower() == category_name.lower() for c in categories):
        return None, "Category with this name already exists."

    new_id = data_service.next_id(ENTITY, ID_FIELD)
    new_category = {
        "category_id": new_id,
        "category_name": category_name,
        "description": description,
    }
    categories.append(new_category)
    data_service.save_data(ENTITY, categories)
    return new_category, None


def search_category(keyword):
    """Naam ya ID se search karo."""
    categories = list_categories()
    keyword = str(keyword).lower().strip()
    results = []
    for c in categories:
        if (keyword in c["category_name"].lower()) or (str(c["category_id"]) == keyword):
            results.append(c)
    return results


def update_category(category_id, new_name=None, new_description=None):
    """Category update karo."""
    categories = list_categories()
    for c in categories:
        if c["category_id"] == category_id:
            if new_name and any(o["category_name"].lower() == new_name.lower() and o is not c for o in categories):
                return None, "Category with this name already exists."
            if new_name:
                c["category_name"] = new_name
            if new_description is not None:
                c["description"] = new_description
            data_service.save_data(ENTITY, categories)
            return c, None
    return None, "Category not found."


def delete_category(category_id):
    """Category delete karo — sirf tab jab koi product associated na ho."""
    categories = list_categories()

    # Check karo category mojood hai ya nahi
    target = None
    for c in categories:
        if c["category_id"] == category_id:
            target = c
            break
    if not target:
        return False, "Category not found."

    # Check karo koi product is category se linked hai ya nahi
    products = data_service.load_data("products")
    if any(p.get("category_id") == category_id for p in products):
        return False, "Cannot delete: products are linked to this category."

    # Delete karo
    categories = [c for c in categories if c["category_id"] != category_id]
    data_service.save_data(ENTITY, categories)
    return True, f"Category '{target['category_name']}' deleted successfully."