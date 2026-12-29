# services/data_service.py

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

FILES = {
    "categories": "categories.json",
    "suppliers": "suppliers.json",
    "products": "products.json",
    "purchases": "purchases.json",
    "purchase_items": "purchase_items.json",
    "sales": "sales.json",
    "sale_items": "sale_items.json",
    "stock_movements": "stock_movements.json",
}


def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def get_file_path(entity):
    if entity not in FILES:
        raise ValueError(f"Unknown entity: {entity}")
    return os.path.join(DATA_DIR, FILES[entity])


def load_data(entity):
    ensure_data_dir()
    path = get_file_path(entity)

    if not os.path.exists(path):
        save_data(entity, [])
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("JSON root must be a list")
        return data
    except (json.JSONDecodeError, ValueError) as e:
        print(f"⚠️  Warning: '{FILES[entity]}' is corrupted ({e}).")
        backup_path = path + ".corrupt.bak"
        try:
            os.replace(path, backup_path)
        except OSError:
            pass
        save_data(entity, [])
        return []


def save_data(entity, data):
    ensure_data_dir()
    path = get_file_path(entity)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except OSError as e:
        print(f"❌ Error saving {FILES[entity]}: {e}")


def next_id(entity, id_field):
    data = load_data(entity)
    if not data:
        return 1
    return max(record.get(id_field, 0) for record in data) + 1


def id_exists(entity, id_field, value):
    data = load_data(entity)
    return any(record.get(id_field) == value for record in data)


def find_by_id(entity, id_field, value):
    data = load_data(entity)
    for record in data:
        if record.get(id_field) == value:
            return record
    return None