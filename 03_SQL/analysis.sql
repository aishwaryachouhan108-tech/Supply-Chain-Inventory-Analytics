-- 1. Total number of orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- 2. Total sales
SELECT ROUND(SUM(sales_amount), 2) AS total_sales
FROM order_items;

-- 3. Total products
SELECT COUNT(*) AS total_products
FROM products;

-- 4. Total warehouses
SELECT COUNT(*) AS total_warehouses
FROM warehouses;