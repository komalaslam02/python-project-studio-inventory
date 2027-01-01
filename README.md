<!-- ==================== ANIMATED BANNER ==================== -->
<p align="center">
  <img src="assets/banner.svg" alt="InventoryPulse Animated Banner" width="100%"/>
</p>

<!-- Badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Storage-JSON%20%2B%20SQLite-F7DF1E?style=for-the-badge&logo=sqlite&logoColor=black" alt="JSON + SQLite"/>
  <img src="https://img.shields.io/badge/Web-Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/UI-Glassmorphism-a78bfa?style=for-the-badge" alt="Glassmorphism"/>
  <img src="https://img.shields.io/badge/License-Educational-34d399?style=for-the-badge" alt="License"/>
</p>

<!-- LIVE PREVIEW BUTTONS -->
<p align="center">
  <a href="https://komalaslam02.github.io/python-project-studio-inventory/web_dashboard/index.html">
    <img src="https://img.shields.io/badge/🚀_LIVE_PREVIEW-Open_Web_Dashboard-a78bfa?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Live Preview"/>
  </a>
  <a href="https://github.com/komalaslam02/python-project-studio-inventory">
    <img src="https://img.shields.io/badge/📦_GitHub-View_Repo-8b5cf6?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repo"/>
  </a>
</p>

---

# 🏪 InventoryPulse: Inventory Management System

## Contents

1. [Project Overview](#1-project-overview)
2. [System Features](#2-system-features)
3. [Methodology](#3-methodology)
4. [Database Design](#4-database-design)
5. [Join Operations](#5-join-operations)
6. [Filtering and Sorting](#6-filtering-and-sorting)
7. [Python & SQL Concepts Used](#7-python--sql-concepts-used)
8. [Project Structure](#8-project-structure)
9. [Installation and Execution](#9-installation-and-execution)
10. [Results](#10-results)
11. [Screenshots](#11-screenshots)
12. [Testing and Test Results](#12-testing-and-test-results)
13. [Limitations and Future Improvements](#13-limitations-and-future-improvements)
14. [Author Details](#14-author-details)
15. [References](#15-references)

---

## 1. Project Overview

A menu-driven inventory system for a retail store, written in Python with **JSON file storage and an added SQLite (SQL) database layer**. It manages categories, suppliers, products, purchases, sales and stock movements, and demonstrates relational concepts (primary keys, foreign keys, one-to-many and many-to-many) both in pure Python/JSON and in a normalized SQL schema. It includes a web dashboard with a Flask backend.

## 2. System Features

- **Category Management:** Add, view, search, update, delete (only if no products linked).
- **Supplier Management:** Add, view, search, update, delete (only if not referenced).
- **Product Management:** Add, view, search, update, delete (only if no transaction history); foreign key validation for category and supplier; price and quantity validation.
- **Purchase Management:** Create purchase with multiple items, auto-calculate subtotals and total, increase stock, create IN stock movements, view purchase history.
- **Sales Management:** Create sale with customer name and multiple items, stock check (prevents insufficient stock), deduct stock, create OUT movements, print receipt.
- **Stock Management:** View current stock, manual adjustment with reason, low-stock and out-of-stock lists, full and per-product movement history.
- **Product Relationship Reports:** 4 combined join-like reports + 5 relationship demonstrations.
- **Filtering and Sorting:** Filter products by category/supplier/price/stock; sort by name, price, quantity, dates, totals; filter purchases/sales/movements.
- **Reports and Analytics:** Inventory, Supplier, Sales and Purchase reports with totals, highest/lowest, best-selling, most-purchased, grouped-by-date and grouped-by-supplier analytics.
- **SQLite Database Layer (NEW):** Normalized 8-table SQL schema with Primary Keys, Foreign Keys, `ON DELETE RESTRICT/CASCADE`, `CHECK` constraints, indexes and transactional stock updates.
- **JSON → SQL Migration (NEW):** Utility scripts to initialize the SQLite database and migrate existing JSON data into SQL tables.
- **Web Dashboard (InventoryPulse):** Glassmorphism UI, dark/light mode, charts, CSV export, real-time filters, purchase/sale modals and Flask API (JSON + SQL) for persistence.

## 3. Methodology

1. **Model:** define entities, keys and relationships (`models/`) and SQL schema (`database/schema.sql`).
2. **Store:** JSON files per entity via `data_service.py` **and/or** SQLite via `database/db_connection.py`.
3. **Apply rules:** validation and stock logic live in `services/` (`*_service.py` for JSON, `sql_service.py` for SQL), shared by console and API.
4. **Present:** console menus (`main.py`) and the web dashboard (`app.py`).
5. **Verify:** automated tests run against a temporary data folder, so project data is not changed.

![Architecture](assets/diagrams/architecture.svg)

| Purchase flow | Sale flow |
|---|---|
| ![Purchase flow](assets/diagrams/purchase_flow.svg) | ![Sale flow](assets/diagrams/sale_flow.svg) |

## 4. Database Design

### Entities and Fields

| Entity | Primary Key | Foreign Keys |
|---|---|---|
| Categories | category_id | — |
| Suppliers | supplier_id | — |
| Products | product_id | category_id → Categories, supplier_id → Suppliers |
| Purchases | purchase_id | supplier_id → Suppliers |
| Purchase Items | purchase_item_id | purchase_id → Purchases, product_id → Products |
| Sales | sale_id | — |
| Sale Items | sale_item_id | sale_id → Sales, product_id → Products |
| Stock Movements | movement_id | product_id → Products |

### Relationships

- Category → Products: One-to-Many
- Supplier → Products: One-to-Many
- Supplier → Purchases: One-to-Many
- Purchase → Purchase Items: One-to-Many
- Product → Purchase Items: One-to-Many
- Sale → Sale Items: One-to-Many
- Product → Sale Items: One-to-Many
- Product → Stock Movements: One-to-Many
- **Many-to-Many:** Sales ↔ Products via Sale Items; Purchases ↔ Products via Purchase Items

### SQL Schema (SQLite)

Implemented in `database/schema.sql` with:

- `PRAGMA foreign_keys = ON`
- `AUTOINCREMENT` primary keys
- `UNIQUE` constraints on category/supplier names
- `CHECK` constraints on prices, quantities and movement types
- `ON DELETE RESTRICT` for master data, `ON DELETE CASCADE` for line items
- Indexes on foreign key columns for faster joins

### ER Diagram

![ER Diagram](assets/inventory_erd.png)

## 5. Join Operations

Related records are combined in Python by matching IDs across lists of dictionaries (JSON mode), **and via SQL `INNER JOIN` / `LEFT JOIN` queries (SQL mode)**.

**JSON example (Product + Category + Supplier):**

```python
categories = {c["category_id"]: c for c in load_data("categories")}
suppliers = {s["supplier_id"]: s for s in load_data("suppliers")}
for p in load_data("products"):
    cat = categories.get(p["category_id"], {})
    sup = suppliers.get(p["supplier_id"], {})
```

**SQL example (`services/sql_service.py`):**

```sql
SELECT p.product_id, p.name, p.quantity, p.purchase_price, p.selling_price,
       c.name AS category_name,
       s.name AS supplier_name
FROM products p
LEFT JOIN categories c ON p.category_id = c.category_id
LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
ORDER BY p.name;
```

Implemented in:

- `services/report_service.py` (JSON joins)
- `services/sql_service.py` (SQL joins)

Relationship demos: products in category, products by supplier, purchases for supplier, items in sale, transactions for product.

## 6. Filtering and Sorting

- **JSON mode:** implemented in `services/filter_service.py` using Python's `sorted()` with key functions.
- **SQL mode:** implemented using `WHERE` clauses and `ORDER BY` in `services/sql_service.py`.
- **Filters:** products by category, supplier, min/max selling price, stock status; purchases by supplier, product, date range; sales by product, date range; stock movements by type, product, date range.
- **Sorting:** product name (A–Z/Z–A), selling price, quantity, purchase price; purchase date and total; sale date and total.

## 7. Python & SQL Concepts Used

**Python:** Variables, data types, conditions, loops, functions, string handling, input validation, exception handling, lists, dictionaries, nested dictionaries, lists of dictionaries, `sorted()` with lambdas, JSON file handling, `os` module, `sqlite3` module, context managers.

**SQL:** `CREATE TABLE`, `PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `CHECK`, `AUTOINCREMENT`, `INSERT`, `UPDATE`, `DELETE`, `SELECT`, `LEFT JOIN`, `WHERE`, `ORDER BY`, `PRAGMA foreign_keys`, transactions (`COMMIT`/`ROLLBACK`), indexes.

## 8. Project Structure

```text
python-project-studio-inventory/
├── main.py                          # console app
├── app.py                           # Flask backend for the dashboard (SQL + JSON)
├── requirements.txt
├── models/                          # entity definitions
│   ├── __init__.py
│   ├── category.py
│   ├── supplier.py
│   ├── product.py
│   ├── purchase.py
│   ├── purchase_item.py
│   ├── sale.py
│   ├── sale_item.py
│   └── stock_movement.py
├── services/                        # business logic
│   ├── __init__.py
│   ├── category_service.py
│   ├── supplier_service.py
│   ├── product_service.py
│   ├── purchase_service.py
│   ├── sales_service.py
│   ├── stock_service.py
│   ├── report_service.py
│   ├── data_service.py
│   ├── filter_service.py
│   └── sql_service.py               # NEW: SQL CRUD + JOINs + transactions
├── data/                            # 8 JSON files (legacy/backup)
│   ├── categories.json
│   ├── suppliers.json
│   ├── products.json
│   ├── purchases.json
│   ├── purchase_items.json
│   ├── sales.json
│   ├── sale_items.json
│   └── stock_movements.json
├── database/                        # NEW: SQLite layer
│   ├── __init__.py
│   ├── inventory.db                 # auto-created SQLite DB
│   ├── schema.sql                   # CREATE TABLE statements
│   ├── seed.sql                     # sample data
│   └── db_connection.py             # connection manager & helpers
├── scripts/                         # NEW: DB utilities
│   ├── init_db.py                   # initialize/reset DB
│   └── migrate_json_to_sql.py       # migrate JSON data into SQLite
├── web_dashboard/                   # index.html
├── tests/                           # automated tests and results
├── assets/                          # banner, ER diagram, charts, flowcharts, screenshots
├── preview.html                     # offline view of this README
└── README.md
```

## 9. Installation and Execution

Python 3.8+ is required. The console app uses only the standard library (SQLite is built into Python).

```bash
# 1. Console app (JSON mode)
python main.py

# 2. Initialize SQLite database
python scripts/init_db.py

# 3. Migrate existing JSON data to SQLite
python scripts/migrate_json_to_sql.py

# 4. Flask dashboard (SQL + JSON API)
pip install -r requirements.txt
python app.py                                   # http://127.0.0.1:5000/

# 5. Run automated tests
python -m unittest -v tests.test_inventory
```

> **Note:** The dashboard loads icons and charts from CDNs, so it needs internet. It caches data in the browser, so after changing data in the console, clear the site's local storage to reload the JSON files.

## 10. Results

Calculated from the JSON files supplied with the project.

| Measure | Value |
|---|---|
| Products / categories / suppliers | 3 / 4 / 3 |
| Units in stock | 31 |
| Stock value at cost | Rs. 3,220 |
| Stock value at selling price | Rs. 4,100 |
| Sales | 2 (Rs. 1,700, 14 units) |
| Best-selling product | Locket (6 units) |
| Purchases on record | 2 (Rs. 524,500, see data notes) |
| Low stock / out of stock | 0 / 0 |

<table align="center">
  <tr>
    <td><img src="assets/charts/stock_levels.svg" alt="Stock levels" width="380"/></td>
    <td><img src="assets/charts/stock_value.png" alt="Stock value" width="380"/></td>
  </tr>
  <tr>
    <td><img src="assets/charts/units_sold.png" alt="Units sold" width="380"/></td>
    <td><img src="assets/charts/sales_by_date.png" alt="Sales by date" width="380"/></td>
  </tr>
</table>

### Data Notes

- Purchase #1 has a total of Rs. 520,000, but its items add up to Rs. 700. This inflates purchase expenditure and the Ali Khan supplier value.
- The recorded sales and purchases have no matching IN/OUT stock movements (only 3 adjustments exist), so these records were not all created through the application.
- `flower` costs Rs. 200 and sells for Rs. 100, a loss on each unit.

The source data has been left unchanged.

### Sample Console Output

```text
Product ID: 2
Quantity: 30
Unit Price: 19
✅ Item added: Product 2, Qty 30, Price 19.0
❌ Insufficient stock for 'flower'. Available: 10, Requested: 30
```

## 11. Screenshots

### Main menu (10 options)
![Main menu](assets/Screenshot/Main%20Menu.png)

### Category menu
![Category menu](assets/Screenshot/Category%20Management.png)

### Supplier menu
![Supplier menu](assets/Screenshot/Supplier%20Management.png)

### Product menu
![Product menu](assets/Screenshot/Product%20Management.png)

### Purchase menu
![Purchase menu](assets/Screenshot/Purchase%20Management.png)

### Sales menu
![Sales menu](assets/Screenshot/Sales%20Management.png)

### Stock menu and a manual adjustment
![Adjust stock](assets/Screenshot/Stock%20Management%20%E2%80%93%20Adjust%20Stock.png)

### All stock movements
![All stock movements](assets/Screenshot/Stock%20Movement%20History%20%28All%29.png)

### Movements for one product
![Movements by product](assets/Screenshot/Stock%20Movement%20History%20%28by%20Product%29.png)

### Relationship reports menu
![Relationship reports menu](assets/Screenshot/Relationship%20Reports%20Menu.png)

### Product, category and supplier join
![Join result](assets/Screenshot/Product%20%2B%20Category%20%2B%20Supplier%20Join%20Result.png)

### Filtering and sorting menu
![Filtering and sorting](assets/Screenshot/Filtering%20and%20Sorting.png)

### Inventory report
![Inventory report](assets/Screenshot/Inventory%20Report.png)

### Supplier report
Captured before purchases were recorded, so it shows zero.

![Supplier report](assets/Screenshot/Supplier%20Report.png)

### categories.json contents
![categories.json](assets/Screenshot/Jason.png)

## 12. Testing and Test Results

15 automated tests; full output in [tests/test_results.txt](tests/test_results.txt).

| # | Test | Status |
|---|---|---|
| 1 | API sale and validation | PASS |
| 2 | Delete linked category blocked | PASS |
| 3 | Delete linked supplier blocked | PASS |
| 4 | Duplicate category | PASS |
| 5 | Duplicate supplier | PASS |
| 6 | Insufficient stock | PASS |
| 7 | Insufficient stock split lines | PASS |
| 8 | Invalid foreign key | PASS |
| 9 | Inventory report totals | PASS |
| 10 | Join report | PASS |
| 11 | Manual adjustment | PASS |
| 12 | Negative update rejected | PASS |
| 13 | Purchase adds stock and movement | PASS |
| 14 | Sale deducts stock and movement | PASS |
| 15 | Sorting and filtering | PASS |

### SQL Layer Verification

| Check | Result |
|---|---|
| `schema.sql` executes cleanly on fresh DB | PASS |
| `init_db.py` creates all 8 tables + indexes | PASS |
| `migrate_json_to_sql.py` imports all entities | PASS |
| `PRAGMA foreign_keys = ON` enforced | PASS |
| SQL JOIN returns category & supplier names | PASS |
| Transactional purchase adds stock + IN movement | PASS |
| Transactional sale rejects insufficient stock | PASS |
| Manual stock adjustment updates quantity + movement | PASS |

### Dashboard Browser Checks

Run in Chromium with the Flask backend, on a temporary copy of the data.

| Check | Result |
|---|---|
| Live JSON data loads | PASS |
| Add product, purchase and sale are saved to JSON | PASS |
| New sale still shown after reload | PASS |
| Dark/light and notification toggles change state | PASS |
| Deleting a category with products is blocked | PASS |

Not tested: CSV download and the other delete actions.

## 13. Limitations and Future Improvements

- JSON storage is single-user, with no authentication and no cross-file transactions.
- Dashboard deletes change only the browser copy; the API has no delete endpoints.
- If the API rejects an entry (for example a duplicate name), the dashboard may still add it to the browser copy.
- Editing a product's quantity directly does not record a stock movement; use **Adjust Stock**.
- SQLite mode is additive; JSON files remain the source of truth for the console app until fully switched.

**Future work:** Full SQLite/SQL Server migration, authentication and roles, delete endpoints, PDF/Excel export, barcode scanning, invoices and backups.

## 14. Author Details

- **Full Name:** Komal Aslam
- **GitHub:** komalaslam02
- **Email:** komalaslamdev@gmail.com

## 15. References

- Python Software Foundation: [json](https://docs.python.org/3/library/json.html), [sqlite3](https://docs.python.org/3/library/sqlite3.html), [unittest](https://docs.python.org/3/library/unittest.html) and [Sorting Techniques](https://docs.python.org/3/howto/sorting.html)
- SQLite: [Foreign Key Support](https://www.sqlite.org/foreignkeys.html)
- Pallets: [Flask documentation](https://flask.palletsprojects.com/)
- [Chart.js documentation](https://www.chartjs.org/docs/latest/)
- [Lucide icons](https://lucide.dev/)