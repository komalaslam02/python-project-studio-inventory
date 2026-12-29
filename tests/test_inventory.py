"""Run: python -m unittest -v tests.test_inventory   (uses a temporary data folder)."""
import tempfile
import unittest

from services import category_service as cats, data_service, filter_service as flt
from services import product_service as prods, purchase_service as purs, report_service as rep
from services import sales_service as sales, stock_service as stock, supplier_service as sups

try:
    from app import app
except ImportError:
    app = None


class InventoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        original = data_service.DATA_DIR
        self.addCleanup(setattr, data_service, "DATA_DIR", original)
        data_service.DATA_DIR = tmp.name
        cats.add_category("Books", "d")
        sups.add_supplier("Ali", "a", "1", "e", "x")
        prods.add_product("Pen", 1, 1, 10, 15, 5, 2)

    def qty(self):
        return prods.list_products()[0]["quantity"]

    def test_duplicate_category(self):
        self.assertIsNotNone(cats.add_category("books", "")[1])

    def test_duplicate_supplier(self):
        self.assertIsNotNone(sups.add_supplier("ALI", "", "", "", "")[1])

    def test_invalid_foreign_key(self):
        self.assertIn("does not exist", prods.add_product("Pad", 9, 1, 1, 1, 1, 1)[1])

    def test_negative_update_rejected(self):
        self.assertIsNotNone(prods.update_product(1, quantity=-1)[1])

    def test_delete_linked_category_blocked(self):
        self.assertFalse(cats.delete_category(1)[0])

    def test_delete_linked_supplier_blocked(self):
        self.assertFalse(sups.delete_supplier(1)[0])

    def test_purchase_adds_stock_and_movement(self):
        record, error = purs.create_purchase(1, [{"product_id": 1, "quantity": 4, "unit_cost": 10}])
        self.assertIsNone(error)
        self.assertEqual((record["total_amount"], self.qty()), (40, 9))
        self.assertEqual(stock.list_movements()[0]["movement_type"], "IN")

    def test_sale_deducts_stock_and_movement(self):
        sales.create_sale("Sara", [{"product_id": 1, "quantity": 2, "unit_price": 15}])
        self.assertEqual(self.qty(), 3)
        self.assertEqual(stock.list_movements()[0]["movement_type"], "OUT")

    def test_insufficient_stock(self):
        self.assertIn("Insufficient", sales.create_sale("S", [{"product_id": 1, "quantity": 6, "unit_price": 1}])[1])

    def test_insufficient_stock_split_lines(self):
        line = {"product_id": 1, "quantity": 3, "unit_price": 1}
        self.assertIn("Insufficient", sales.create_sale("S", [line, line])[1])
        self.assertEqual((self.qty(), sales.list_sales()), (5, []))

    def test_manual_adjustment(self):
        stock.adjust_stock(1, 1, "damaged")
        self.assertEqual(stock.list_movements()[0]["quantity"], -4)
        self.assertEqual(len(stock.low_stock_products()), 1)

    def test_join_report(self):
        row = rep.product_category_supplier_report()[0]
        self.assertEqual((row["category_name"], row["supplier_name"]), ("Books", "Ali"))

    def test_sorting_and_filtering(self):
        prods.add_product("apple", 1, 1, 1, 2, 0, 1)
        names = [p["product_name"] for p in flt.sort_products(prods.list_products())]
        self.assertEqual(names, ["apple", "Pen"])
        self.assertEqual(len(flt.filter_products(stock_status="out")), 1)

    def test_inventory_report_totals(self):
        r = rep.inventory_report()
        self.assertEqual((r["total_purchase_value"], r["total_selling_value"]), (50, 75))

    @unittest.skipUnless(app, "Flask not installed")
    def test_api_sale_and_validation(self):
        client = app.test_client()
        body = {"customer_name": "S", "items": [{"product_id": 1, "quantity": 1, "unit_price": 15}]}
        self.assertEqual(client.post("/api/sales", json=body).status_code, 201)
        self.assertEqual(client.post("/api/sales", json={}).status_code, 400)
        self.assertEqual(self.qty(), 4)


if __name__ == "__main__":
    unittest.main()
