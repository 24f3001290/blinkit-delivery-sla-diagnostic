-- Verify table row counts

SELECT COUNT(*) AS store_count
FROM dark_stores;
-- Expected: 13

SELECT COUNT(*) AS hour_band_count
FROM hour_bands;
-- Expected: 17

SELECT COUNT(*) AS order_count
FROM orders;
-- Expected: 6000


-- Verify order status counts

SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status;

-- Expected:
-- Cancelled: 384
-- Delivered: 5616