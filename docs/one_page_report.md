# Blinkit Delivery SLA Diagnostic Report

**Headline:** Sub-10-minute delivery compliance is 79.01% across 5,616 delivered orders (missing the 80% target) and fell from 80.97% in days 1–7 to 76.14% in days 22–28.

**Audience & Timeline:** Regional Operations Director and cluster/fleet leads; weekly operations review ahead of the end-of-next-quarter target deadline.

**Data Source & Period:** Simulated `blinkit_sla.db` (`orders`, `dark_stores`, `hour_bands`) covering 28 days from `2026-10-05` to `2026-11-01` (6,000 total orders; 5,616 delivered, 384 cancelled; `order_date`).

## Decision Required
Decided by the **Regional Operations Director**: whether to concentrate rider/picker staffing and pause new-customer promotions in specific underperforming cluster–hour cells rather than adding capacity uniformly across Mumbai and Bengaluru.

## What We Found
- **Overall & trend:** Overall compliance is `79.01%` vs. the `80%` target, dropping `4.83` percentage points from `80.97%` (first 7 days) to `76.14%` (last 7 days); single-day compliance hit `72.86%` on `2026-10-31` (`76.5%` on day 1, `73.91%` on day 28).
- **Worst cluster–hour cells:** `Whitefield - Lunch` is `42.63%` (`n = 251`, mean `11.07` min, median `11` min), `Andheri - Evening` is `48.49%` (`n = 332`, mean `11.95` min, median `11` min), and `Koramangala - Evening` is `59.54%` (vs. `Thane - Morning` at `93.4%`, `n = 197`, mean `8.17` min, median `8` min).
- **Category & hour gaps:** `Fruits & Vegetables` is `62.4%` vs. `84.74%` for `Dairy & Bread` and `83.56%` for `Snacks & Beverages`; `Evening` is `69.17%` vs. `Morning` at `89.92%`.

## Evidence
`docs/requirements.md`, `02_aggregation_joins.sql`, `03_segments.sql`, `04_trend.sql`, `cluster_band_cells.csv`, `daily_compliance.csv`, `category_compliance.csv`, `kpi_summary.csv`, `focus_delivery_minutes.csv`, Part C `.xlsx`, `docs/dashboard_spec.md`.

## Recommendation
- **Target** `Whitefield - Lunch` and `Andheri - Evening` with peak-window rider and store staffing before expanding city-wide headcount.
- **Pause** aggressive new-customer promotions in `Whitefield - Lunch`, `Andheri - Evening`, and `Koramangala - Evening` until compliance recovers above `80%`.
- **Review** `Fruits & Vegetables` picking and prep workflows in high-volume clusters to close the gap against `Dairy & Bread` (`84.74%`).

## Next Steps
- **Regional Operations Director:** Approve targeted cell allocation and promo holdback by Friday of the weekly review.
- **Cluster & Fleet Leads:** Reassign shift coverage for `Whitefield - Lunch` and `Andheri - Evening` within 7 days.
- **Data Analyst:** Track weekly `kpi_summary.csv` and `cluster_band_cells.csv` updates through quarter-end.

## Limitations
Data is simulated (`generate_data.py`), so root causes behind slowdowns are **cause unknown** from order logs alone; single-day figures are noisy (~200 delivered orders/day), and `<= 10` vs. `< 10` minutes (`79.01%` vs. `57.75%`) depends on the written SLA rule.
