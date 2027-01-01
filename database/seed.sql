-- ============================================================
-- InventoryPulse – Seed Data
-- ============================================================
PRAGMA foreign_keys = ON;

-- Categories
INSERT OR IGNORE INTO categories (category_id, name, description) VALUES
(1, 'Electronics', 'Electronic gadgets and devices'),
(2, 'Accessories', 'Fashion and daily accessories'),
(3, 'Flowers', 'Decorative flowers and gifts');

-- Suppliers
INSERT OR IGNORE INTO suppliers (supplier_id, name, phone, email, address) VALUES
(1, 'TechWorld Supplies', '0300-1234567', 'techworld@example.com', 'Karachi'),
(2, 'GiftHub Traders', '0301-7654321', 'gifthub@example.com', 'Lahore');

-- Products
INSERT OR IGNORE INTO products (product_id, name, category_id, supplier_id, purchase_price, selling_price, quantity, reorder_level) VALUES
(1, 'flower', 3, 2, 60.0, 100.0, 10, 5),
(2, 'Locket', 2, 2, 150.0, 250.0, 18, 5),
(3, 'watches', 2, 2, 120.0, 200.0, 9, 4),
(4, 'Headphone', 1, 1, 1000.0, 1500.0, 1, 3),
(5, 'Laptop', 1, 1, 3500.0, 4200.0, 0, 2);

-- Sample Purchase
INSERT OR IGNORE INTO purchases (purchase_id, supplier_id, purchase_date, total_amount) VALUES
(1, 1, '2026-12-28', 4500.0);

INSERT OR IGNORE INTO purchase_items (purchase_item_id, purchase_id, product_id, quantity, unit_price, subtotal) VALUES
(1, 1, 4, 2, 1000.0, 2000.0),
(2, 1, 5, 1, 3500.0, 3500.0);

-- Sample Sale
INSERT OR IGNORE INTO sales (sale_id, customer_name, sale_date, total_amount) VALUES
(1, 'Ali Khan', '2026-12-29', 250.0);

INSERT OR IGNORE INTO sale_items (sale_item_id, sale_id, product_id, quantity, unit_price, subtotal) VALUES
(1, 1, 2, 1, 250.0, 250.0);

-- Stock Movements
INSERT OR IGNORE INTO stock_movements (movement_id, product_id, movement_type, quantity, reason, movement_date) VALUES
(1, 4, 'IN', 2, 'Purchase #1', '2026-12-28 10:00:00'),
(2, 5, 'IN', 1, 'Purchase #1', '2026-12-28 10:00:00'),
(3, 2, 'OUT', 1, 'Sale #1', '2026-12-29 11:00:00'),
(4, 1, 'ADJUSTMENT', -5, 'new stock', '2026-12-29 05:08:18');