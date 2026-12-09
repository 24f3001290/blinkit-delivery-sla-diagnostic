
-- Task 5: Daily SLA compliance

SELECT
    DATE(order_ts) AS order_date,
    COUNT(*) AS total_orders,
    100.0 * SUM(
        CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END
    ) / COUNT(*) AS compliance_percentage
FROM orders
WHERE status = 'Delivered'
GROUP BY DATE(order_ts)
ORDER BY order_date;
