# models/product.py
"""
Product Entity
--------------
Fields:
    product_id (PK)   : int
    product_name      : str
    category_id (FK)  : int -> Categories
    supplier_id (FK)  : int -> Suppliers
    purchase_price    : float
    selling_price     : float
    quantity          : int
    reorder_level     : int
    created_at        : str

Relationships:
    Many Products -> One Category
    Many Products -> One Supplier
    One Product -> Many Purchase Items
    One Product -> Many Sale Items
    One Product -> Many Stock Movements
"""

PRODUCT_FIELDS = [
    "product_id", "product_name", "category_id", "supplier_id",
    "purchase_price", "selling_price", "quantity",
    "reorder_level", "created_at"
]