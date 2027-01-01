"""
InventoryPulse – SQLite Database Connection Manager
===================================================
Provides a singleton-like connection helper, row-to-dict conversion,
and utility functions to initialize the database from schema.sql.
"""

import os
import sqlite3
from contextlib import contextmanager

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_DIR = os.path.join(BASE_DIR, "database")
DB_PATH = os.path.join(DB_DIR, "inventory.db")
SCHEMA_PATH = os.path.join(DB_DIR, "schema.sql")
SEED_PATH = os.path.join(DB_DIR, "seed.sql")


def get_connection():
    """Create and return a SQLite connection with foreign keys enabled."""
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Allows dict-like access
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


@contextmanager
def db_cursor(commit=False):
    """
    Context manager for safe DB operations.
    Usage:
        with db_cursor(commit=True) as cur:
            cur.execute("INSERT ...")
    """
    conn = get_connection()
    try:
        cur = conn.cursor()
        yield cur
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def row_to_dict(row):
    """Convert sqlite3.Row to a plain Python dict."""
    return dict(row) if row is not None else None


def rows_to_dicts(rows):
    """Convert a list of sqlite3.Row to a list of dicts."""
    return [dict(r) for r in rows]


def init_db(seed=True):
    """
    Initialize the SQLite database using schema.sql (and optionally seed.sql).
    Safe to call multiple times (uses IF NOT EXISTS).
    """
    if not os.path.exists(SCHEMA_PATH):
        raise FileNotFoundError(f"Schema file not found: {SCHEMA_PATH}")

    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema_sql = f.read()

    conn = get_connection()
    try:
        conn.executescript(schema_sql)
        if seed and os.path.exists(SEED_PATH):
            with open(SEED_PATH, "r", encoding="utf-8") as f:
                seed_sql = f.read()
            conn.executescript(seed_sql)
        conn.commit()
        print(f"✅ Database initialized at: {DB_PATH}")
    finally:
        conn.close()


def drop_all_tables():
    """DANGER: Drops all user tables (for testing/reset)."""
    tables = [
        "stock_movements", "sale_items", "sales",
        "purchase_items", "purchases", "products",
        "suppliers", "categories"
    ]
    conn = get_connection()
    try:
        conn.execute("PRAGMA foreign_keys = OFF;")
        for t in tables:
            conn.execute(f"DROP TABLE IF EXISTS {t};")
        conn.commit()
        print("⚠️ All tables dropped.")
    finally:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.close()


if __name__ == "__main__":
    # Run this file directly to initialize the database
    init_db(seed=True)