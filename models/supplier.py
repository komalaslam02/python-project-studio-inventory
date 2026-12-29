# models/supplier.py
"""
Supplier Entity
---------------
Fields:
    supplier_id (PK) : int
    supplier_name    : str
    contact_person   : str
    phone            : str
    email            : str
    address          : str

Relationships:
    One Supplier -> Many Products
    One Supplier -> Many Purchases
"""

SUPPLIER_FIELDS = [
    "supplier_id", "supplier_name", "contact_person",
    "phone", "email", "address"
]