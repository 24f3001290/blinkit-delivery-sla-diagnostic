-- (a) Overall SLA compliance: 10 minutes or less

SELECT
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS compliance_percentage
FROM orders
WHERE status = 'Delivered';


-- Strictly under 10 minutes (less than 10)

SELECT
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes < 10 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS strict_compliance_percentage
FROM orders
WHERE status = 'Delivered';

-- (b) SLA compliance by city

SELECT
    ds.city,
    ROUND(
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS compliance_percentage
FROM orders o
INNER JOIN dark_stores ds
    ON o.store_id = ds.store_id
WHERE o.status = 'Delivered'
GROUP BY ds.city
ORDER BY ds.city;


-- SLA compliance by cluster

SELECT
    ds.cluster,
    ROUND(
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS compliance_percentage
FROM orders o
INNER JOIN dark_stores ds
    ON o.store_id = ds.store_id
WHERE o.status = 'Delivered'
GROUP BY ds.cluster
ORDER BY ds.cluster;

-- (c) SLA compliance by hour band

SELECT
    h.band,
    ROUND(
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS compliance_percentage
FROM orders o
INNER JOIN hour_bands h
    ON STRFTIME('%H', o.order_ts) = h.hour_text
WHERE o.status = 'Delivered'
GROUP BY h.band
ORDER BY h.band;
-- (d) SLA compliance by product category

SELECT
    category,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS compliance_percentage
FROM orders
WHERE status = 'Delivered'
GROUP BY category
HAVING COUNT(*) > 1000
ORDER BY category;
-- (e) Count orders handled by each store
-- Include stores with zero orders

SELECT
    ds.store_name,
    ds.cluster,
    COUNT(o.order_id) AS orders_handled
FROM dark_stores ds
LEFT JOIN orders o
    ON ds.store_id = o.store_id
GROUP BY ds.store_id, ds.store_name, ds.cluster
ORDER BY orders_handled ASC, ds.store_name;
