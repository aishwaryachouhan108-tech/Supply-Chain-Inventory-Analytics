
-- 1. Region-wise Sales
SELECT
    o.region,
    ROUND(SUM(oi.sales_amount), 2) AS total_sales
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.region
ORDER BY total_sales DESC;

-- 2. Customer Segment-wise Sales
SELECT
    o.customer_segment,
    ROUND(SUM(oi.sales_amount), 2) AS total_sales
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.customer_segment
ORDER BY total_sales DESC;

-- 3. Top 5 Selling Products
SELECT
    p.product_name,
    SUM(oi.quantity) AS units_sold,
    ROUND(SUM(oi.sales_amount), 2) AS total_sales
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY units_sold DESC
LIMIT 5;

-- 4. Warehouse-wise Inventory
SELECT
    w.warehouse_id,
    w.warehouse_name,
    SUM(i.stock_on_hand) AS total_stock,
    ROUND(SUM(i.inventory_value), 2) AS inventory_value
FROM inventory i
JOIN warehouses w ON i.warehouse_id = w.warehouse_id
GROUP BY w.warehouse_id, w.warehouse_name
ORDER BY inventory_value DESC;

-- 5. Delivery Performance
SELECT
    delivery_status,
    COUNT(*) AS shipment_count,
    ROUND(AVG(delivery_days), 2) AS avg_delivery_days
FROM shipments
GROUP BY delivery_status;
