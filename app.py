"""
InventoryPulse – Flask API (SQLite version)
Run: python app.py
"""

import os
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from database.db_connection import init_db
from services import sql_service

app = Flask(__name__, static_folder="web_dashboard", static_url_path="")
CORS(app)

# Auto-init DB on startup
init_db(seed=False)


@app.route("/")
def index():
    return send_from_directory("web_dashboard", "index.html")


# ---------- DASHBOARD ----------
@app.route("/api/dashboard")
def dashboard():
    return jsonify(sql_service.get_dashboard_kpis())


# ---------- PRODUCTS (JOIN) ----------
@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify(sql_service.get_products_with_details())


@app.route("/api/products", methods=["POST"])
def create_product():
    data = request.json
    pid = sql_service.add_product(
        data["name"], data["category_id"], data["supplier_id"],
        data["purchase_price"], data["selling_price"],
        data.get("quantity", 0), data.get("reorder_level", 5)
    )
    return jsonify({"product_id": pid, "message": "Product added"}), 201


# ---------- CATEGORIES ----------
@app.route("/api/categories", methods=["GET"])
def get_categories():
    return jsonify(sql_service.get_all_categories())


@app.route("/api/categories", methods=["POST"])
def create_category():
    data = request.json
    cid = sql_service.add_category(data["name"], data.get("description", ""))
    return jsonify({"category_id": cid, "message": "Category added"}), 201


# ---------- SUPPLIERS ----------
@app.route("/api/suppliers", methods=["GET"])
def get_suppliers():
    return jsonify(sql_service.get_all_suppliers())


@app.route("/api/suppliers", methods=["POST"])
def create_supplier():
    data = request.json
    sid = sql_service.add_supplier(
        data["name"], data.get("phone", ""), data.get("email", ""), data.get("address", "")
    )
    return jsonify({"supplier_id": sid, "message": "Supplier added"}), 201


# ---------- PURCHASES ----------
@app.route("/api/purchases", methods=["POST"])
def create_purchase():
    data = request.json
    try:
        pid, total = sql_service.create_purchase(
            data["supplier_id"], data["purchase_date"], data["items"]
        )
        return jsonify({"purchase_id": pid, "total": total}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ---------- SALES ----------
@app.route("/api/sales", methods=["POST"])
def create_sale():
    data = request.json
    try:
        sid, total = sql_service.create_sale(
            data.get("customer_name", "Walk-in"), data["sale_date"], data["items"]
        )
        return jsonify({"sale_id": sid, "total": total}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------- STOCK ADJUSTMENT ----------
@app.route("/api/stock/adjust", methods=["POST"])
def adjust_stock():
    data = request.json
    try:
        sql_service.adjust_stock(
            data["product_id"], data["change"], data.get("reason", ""), data["movement_date"]
        )
        return jsonify({"message": "Stock adjusted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True, port=5000)