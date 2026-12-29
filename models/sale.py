# models/sale.py
"""
Sale Entity + Sale Item Entity
------------------------------
Sales:
    sale_id (PK)     : int
    customer_name    : str
    sale_date        : str
    total_amount     : float

Sale Items:
    sale_item_id (PK) : int
    sale_id (FK)      : int -> Sales
    product_id (FK)   : int -> Products
    quantity          : int
    unit_price        : float
    subtotal          : float

Relationships:
    One Sale -> Many Sale Items
    Many Sales <-> Many Products (through Sale Items)
"""

SALE_FIELDS = [
    "sale_id", "customer_name", "sale_date", "total_amount"
]

SALE_ITEM_FIELDS = [
    "sale_item_id", "sale_id", "product_id",
    "quantity", "unit_price", "subtotal"
]