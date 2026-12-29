"""Flask backend for the InventoryPulse dashboard. Reuses the console app's services."""
from flask import Flask, jsonify, redirect, request, send_from_directory

from services import (category_service, data_service, product_service, purchase_service,
                      sales_service, stock_service, supplier_service)

app = Flask(__name__, static_folder=None)


@app.get("/")
def home():
    return redirect("/web_dashboard/index.html")


@app.get("/web_dashboard/<path:name>")
def dashboard(name):
    return send_from_directory(f"{data_service.BASE_DIR}/web_dashboard", name)


@app.get("/data/<name>.json")
def data(name):
    if name not in data_service.FILES:
        return jsonify(error="Not found"), 404
    return jsonify(data_service.load_data(name))


def reply(record, error):
    return (jsonify(error=error), 400) if error else (jsonify(record), 201)


def text(body, key):
    return str(body.get(key, "")).strip()


def items_from(body, price_key):
    return [{"product_id": int(i["product_id"]), "quantity": int(i["quantity"]),
             price_key: float(i[price_key])} for i in body["items"]]


@app.errorhandler(KeyError)
@app.errorhandler(ValueError)
@app.errorhandler(TypeError)
def bad_input(_):
    return jsonify(error="Invalid or missing input."), 400


@app.post("/api/categories")
def add_category():
    b = request.get_json()
    if not text(b, "category_name"):
        return reply(None, "Name cannot be empty.")
    return reply(*category_service.add_category(text(b, "category_name"), text(b, "description")))


@app.post("/api/suppliers")
def add_supplier():
    b = request.get_json()
    if not text(b, "supplier_name"):
        return reply(None, "Name cannot be empty.")
    keys = ("supplier_name", "contact_person", "phone", "email", "address")
    return reply(*supplier_service.add_supplier(*(text(b, k) for k in keys)))


@app.post("/api/products")
def add_product():
    b = request.get_json()
    if not text(b, "product_name"):
        return reply(None, "Name cannot be empty.")
    return reply(*product_service.add_product(
        text(b, "product_name"), int(b["category_id"]), int(b["supplier_id"]),
        float(b["purchase_price"]), float(b["selling_price"]),
        int(b["quantity"]), int(b["reorder_level"])))


@app.post("/api/stock/adjust")
def adjust_stock():
    b = request.get_json()
    quantity = int(b["new_quantity"])
    if quantity < 0 or not text(b, "reason"):
        return reply(None, "Quantity must be 0 or more and a reason is required.")
    product = stock_service.adjust_stock(int(b["product_id"]), quantity, text(b, "reason"))
    return reply(product, None if product else "Product not found.")


@app.post("/api/purchases")
def add_purchase():
    b = request.get_json()
    return reply(*purchase_service.create_purchase(int(b["supplier_id"]), items_from(b, "unit_cost")))


@app.post("/api/sales")
def add_sale():
    b = request.get_json()
    return reply(*sales_service.create_sale(text(b, "customer_name"), items_from(b, "unit_price")))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
