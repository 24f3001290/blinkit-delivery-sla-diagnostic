
import sqlite3
import csv

DB = "blinkit_sla.db"

conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row

def export_csv(filename, columns, rows):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)
    print(f"{filename}: {len(rows)} rows exported")


# 1. Cluster and hour-band cells with rankings
cell_query = """
WITH cell_metrics AS (
    SELECT
        ds.city,
        ds.cluster,
        h.band,
        ds.cluster || ' - ' || h.band AS cell_label,
        COUNT(*) AS delivered_orders,
        SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
            AS within_sla_orders,
        ROUND(
            100.0 * SUM(
                CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END
            ) / COUNT(*), 2
        ) AS compliance_pct,
        ROUND(AVG(o.delivery_minutes), 2) AS avg_minutes
    FROM orders o
    JOIN dark_stores ds
        ON o.store_id = ds.store_id
    JOIN hour_bands h
        ON STRFTIME('%H', o.order_ts) = h.hour_text
    WHERE o.status = 'Delivered'
    GROUP BY ds.city, ds.cluster, h.band
    HAVING COUNT(*) >= 150
),
ranked_cells AS (
    SELECT *,
        RANK() OVER (
            PARTITION BY city ORDER BY compliance_pct ASC
        ) AS rank_in_city,
        RANK() OVER (
            ORDER BY compliance_pct ASC
        ) AS rank_overall
    FROM cell_metrics
)
SELECT
    city, cluster, band, cell_label,
    delivered_orders, within_sla_orders,
    compliance_pct, avg_minutes, rank_overall
FROM ranked_cells
ORDER BY rank_overall;
"""

cell_rows = conn.execute(cell_query).fetchall()

export_csv(
    "cluster_band_cells.csv",
    [
        "city", "cluster", "band", "cell_label",
        "delivered_orders", "within_sla_orders",
        "compliance_pct", "avg_minutes", "rank_overall"
    ],
    [tuple(row) for row in cell_rows]
)


# 2. Daily compliance
daily_query = """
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
"""

daily_rows = conn.execute(daily_query).fetchall()

export_csv(
    "daily_compliance.csv",
    ["order_date", "total_orders", "compliance_percentage"],
    [tuple(row) for row in daily_rows]
)


# 3. Category compliance — all five categories
category_query = """
SELECT
    category,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(
            CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END
        ) / COUNT(*), 2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered'
GROUP BY category
ORDER BY compliance_pct ASC;
"""

category_rows = conn.execute(category_query).fetchall()

export_csv(
    "category_compliance.csv",
    ["category", "delivered_orders", "compliance_pct"],
    [tuple(row) for row in category_rows]
)


# 4. KPI summary
def weighted_compliance(rows):
    total_orders = sum(row["total_orders"] for row in rows)
    weighted_total = sum(
        row["total_orders"] * row["compliance_percentage"]
        for row in rows
    )
    return round(weighted_total / total_orders, 2)


overall = conn.execute("""
SELECT ROUND(
    100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
    / COUNT(*), 2
)
FROM orders
WHERE status = 'Delivered';
""").fetchone()[0]

first_7 = weighted_compliance(daily_rows[:7])
last_7 = weighted_compliance(daily_rows[-7:])

kpi_rows = [(overall, first_7, last_7)]

export_csv(
    "kpi_summary.csv",
    ["overall_compliance_pct", "first_7_days_pct", "last_7_days_pct"],
    kpi_rows
)


# 5. Delivery minutes for focus cells
focus_query = """
WITH cell_metrics AS (
    SELECT
        ds.city,
        ds.cluster,
        h.band,
        ROUND(
            100.0 * SUM(
                CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END
            ) / COUNT(*), 2
        ) AS compliance_pct
    FROM orders o
    JOIN dark_stores ds
        ON o.store_id = ds.store_id
    JOIN hour_bands h
        ON STRFTIME('%H', o.order_ts) = h.hour_text
    WHERE o.status = 'Delivered'
    GROUP BY ds.city, ds.cluster, h.band
    HAVING COUNT(*) >= 150
),
ranked_cells AS (
    SELECT *,
        RANK() OVER (
            PARTITION BY city ORDER BY compliance_pct ASC
        ) AS rank_in_city,
        RANK() OVER (
            ORDER BY compliance_pct ASC
        ) AS rank_overall
    FROM cell_metrics
),
selected_cells AS (
    SELECT city, cluster, band
    FROM ranked_cells
    WHERE rank_in_city = 1
       OR rank_overall = (SELECT MAX(rank_overall) FROM ranked_cells)
)
SELECT
    o.order_id,
    ds.city,
    ds.cluster,
    h.band,
    o.delivery_minutes
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN hour_bands h
    ON STRFTIME('%H', o.order_ts) = h.hour_text
JOIN selected_cells sc
    ON ds.city = sc.city
   AND ds.cluster = sc.cluster
   AND h.band = sc.band
WHERE o.status = 'Delivered'
ORDER BY ds.cluster, h.band, o.order_id;
"""

focus_rows = conn.execute(focus_query).fetchall()

export_csv(
    "focus_delivery_minutes.csv",
    ["order_id", "city", "cluster", "band", "delivery_minutes"],
    [tuple(row) for row in focus_rows]
)


# Final checks
print("\nKPI values:")
print("Overall compliance:", overall)
print("First 7 days:", first_7)
print("Last 7 days:", last_7)

print("\nExpected row-count checks:")
expected = {
    "cluster_band_cells.csv": (len(cell_rows), 24),
    "daily_compliance.csv": (len(daily_rows), 28),
    "category_compliance.csv": (len(category_rows), 5),
    "kpi_summary.csv": (len(kpi_rows), 1),
    "focus_delivery_minutes.csv": (len(focus_rows), 780)
}

for filename, (actual, target) in expected.items():
    status = "PASS" if actual == target else "CHECK"
    print(f"{filename}: {actual}/{target} — {status}")

conn.close()
