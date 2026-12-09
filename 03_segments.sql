-- Task 4: Cluster and hour-band compliance

SELECT
    ds.cluster,
    h.band,
    COUNT(*) AS total_orders,
    ROUND(
        100.0 * SUM(
            CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS compliance_percentage
FROM orders o
INNER JOIN dark_stores ds
    ON o.store_id = ds.store_id
INNER JOIN hour_bands h
    ON STRFTIME('%H', o.order_ts) = h.hour_text
WHERE o.status = 'Delivered'
GROUP BY ds.cluster, h.band
ORDER BY compliance_percentage ASC
LIMIT 3;