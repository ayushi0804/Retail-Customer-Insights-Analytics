-- 1. Overall KPIs
SELECT COUNT(*) AS total_orders,
       SUM(is_returned) AS returned_orders,
       ROUND(100.0 * SUM(is_returned) / COUNT(*), 2) AS return_rate_pct,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(AVG(revenue), 2) AS average_order_value
FROM retail_orders;

-- 2. Brand-wise return rate (compare rates, not just counts)
SELECT brand, COUNT(*) AS orders, SUM(is_returned) AS returned_orders,
       ROUND(100.0 * SUM(is_returned) / COUNT(*), 2) AS return_rate_pct
FROM retail_orders
GROUP BY brand
ORDER BY return_rate_pct DESC;

-- 3. Return reasons
SELECT return_reason, COUNT(*) AS returned_orders
FROM retail_orders
WHERE is_returned = 1
GROUP BY return_reason
ORDER BY returned_orders DESC;

-- 4. Category and city drill-down
SELECT category, city, COUNT(*) AS orders,
       ROUND(100.0 * SUM(is_returned) / COUNT(*), 2) AS return_rate_pct
FROM retail_orders
GROUP BY category, city
ORDER BY return_rate_pct DESC;

-- 5. Monthly trend
SELECT strftime('%Y-%m', order_date) AS order_month,
       COUNT(*) AS orders, SUM(is_returned) AS returned_orders,
       ROUND(100.0 * SUM(is_returned) / COUNT(*), 2) AS return_rate_pct
FROM retail_orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;
