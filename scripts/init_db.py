"""
InventoryPulse – Initialize SQLite Database
Run: python scripts/init_db.py
"""

import os
import sys

# Ensure project root is on sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from database.db_connection import init_db, drop_all_tables, DB_PATH


def main():
    print("=" * 55)
    print("  InventoryPulse – Database Initialization")
    print("=" * 55)

    if os.path.exists(DB_PATH):
        choice = input("Database already exists. Drop & recreate? (y/n): ").strip().lower()
        if choice == "y":
            drop_all_tables()
        else:
            print("Keeping existing tables. Applying schema (IF NOT EXISTS)...")

    init_db(seed=True)

    print("\n✅ Done! You can now run the app.")
    print(f"📁 DB Path: {DB_PATH}")


if __name__ == "__main__":
    main()