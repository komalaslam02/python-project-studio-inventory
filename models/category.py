# models/category.py
"""
Category Entity
---------------
Fields:
    category_id (PK) : int
    category_name    : str
    description      : str

Relationships:
    One Category -> Many Products
"""

CATEGORY_FIELDS = ["category_id", "category_name", "description"]