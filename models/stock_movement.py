# models/stock_movement.py
"""
Stock Movement Entity
---------------------
Fields:
    movement_id (PK) : int
    product_id (FK)  : int -> Products
    movement_type    : str  (IN / OUT / ADJUSTMENT)
    quantity         : int
    reference_id     : int  (purchase_id for IN, sale_id for OUT)
    movement_date    : str
    reason           : str

Relationships:
    Many Stock Movements -> One Product
"""

MOVEMENT_FIELDS = [
    "movement_id", "product_id", "movement_type",
    "quantity", "reference_id", "movement_date", "reason"
]