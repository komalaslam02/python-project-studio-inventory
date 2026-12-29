# models/purchase.py
"""
Purchase Entity + Purchase Item Entity
--------------------------------------
Purchases:
    purchase_id (PK)  : int
    supplier_id (FK)  : int -> Suppliers
    purchase_date     : str
    total_amount      : float
    status            : str

Purchase Items:
    purchase_item_id (PK) : int
    purchase_id (FK)      : int -> Purchases
    product_id (FK)       : int -> Products
    quantity              : int
    unit_cost             : float
    subtotal              : float

Relationships:
    One Purchase -> Many Purchase Items
    Many Purchases -> One Supplier
"""

PURCHASE_FIELDS = [
    "purchase_id", "supplier_id", "purchase_date",
    "total_amount", "status"
]

PURCHASE_ITEM_FIELDS = [
    "purchase_item_id", "purchase_id", "product_id",
    "quantity", "unit_cost", "subtotal"
]