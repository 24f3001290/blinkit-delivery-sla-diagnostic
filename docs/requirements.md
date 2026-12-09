# Blinkit Delivery SLA Diagnostic — Part A: Requirements & KPI Definition

## 1. Project Overview
Blinkit's regional operations director has noticed that the share of orders delivered within the 10-minute promise is slipping in Mumbai and Bengaluru. Currently, the director receives only one weekly city-wide compliance figure, which shows that something is wrong but does not identify which dark-store clusters, operating hours, or product categories are causing delays.

This project analyses four weeks of simulated Blinkit order data (`2026-10-05` to `2026-11-01`), segments delivery compliance by city, dark-store cluster, hour band, and product category, examines the three weakest operational segments in detail, and provides a dashboard specification and actionable report for weekly operations reviews rather than real-time monitoring. All data in this project is simulated for the exercise and does not describe real Blinkit operations.

## 2. Stakeholder Grid

| Stakeholder | Interest Level | Influence | Quadrant | Action I Will Take |
| :--- | :--- | :--- | :--- | :--- |
| Regional Operations Director | Cares a lot | Can change, approve or block the work | Manage Closely | Align on requirements, validate findings, and support weekly rider/staffing and promotion decisions. |
| Dark-Store Managers | Cares a lot | Can change, approve or block the work | Manage Closely | Share cluster and hour-band performance gaps and gather practical feedback on store-level execution. |
| Rider-Fleet Lead | Cares a lot | Can change, approve or block the work | Manage Closely | Review peak-hour bottlenecks and coordinate targeted rider allocation where needed. |
| Data and Analytics Team | Cares a lot | Cannot change, approve or block the work | Keep Informed | Cross-check SQL definitions, denominators, and export logic against official metric standards. |
| Category and Promotions Team | Cares a lot | Cannot change, approve or block the work | Keep Informed | Share category-level compliance results so promotion timing and volume can be reviewed in lagging segments. |
| Finance Team | Cares less | Can change, approve or block the work | Keep Satisfied | Provide clear, evidence-backed summaries when staffing or promotion changes carry budget implications. |
| Customer Support Team | Cares less | Cannot change, approve or block the work | Monitor | Track complaint themes at a high level without building per-ticket or real-time queues. |

### Official Number Owners
- **Data and Analytics Team** owns the official delivery-time and compliance calculation methodology that our KPI must match.
- **Operations Team** owns the official order-status records (`Delivered` vs. `Cancelled`) and delivery-time capture rules.
- **Regional Operations Director** owns the operational performance target (`>= 80%`) and weekly review decisions.

## 3. Stakeholder Questions and Playback

### Rewritten Questions
- **Original:** "Do you want a bar chart or a line chart?"  
  **Rewritten:** What comparisons over time or across clusters and hours would help you spot where delivery compliance is falling short?  
  **Why the original was poor:** It jumps straight to chart formatting before clarifying what operational comparison the director needs.
- **Original:** "Should it be real-time?"  
  **Rewritten:** How often do you review delivery performance to make rider, staffing, or promotion decisions, and what happens if you only see a weekly summary?  
  **Why the original was poor:** It nudges a yes/no technical choice instead of asking about decision cadence and operational impact.
- **Original:** "Do you need every late order listed?"  
  **Rewritten:** Which groupings of clusters, time windows, or categories help you decide where to add capacity or hold back promotions?  
  **Why the original was poor:** It asks about raw row-level listings rather than the segment patterns needed to act.

### Playback
The regional operations director initially asked for a real-time dashboard listing every late order across all stores, but what she actually needs is a weekly view that pinpoints which dark-store clusters and operating hours are pulling down compliance so she can add riders or staff where needed and hold back new-customer promotions in strained areas instead of adding riders everywhere based on a single city average. We will build a diagnostic from four weeks of simulated `blinkit_sla.db` order data (`2026-10-05` to `2026-11-01`) that measures sub-10-minute compliance on delivered orders across cities, clusters, hour bands, and categories, highlights the worst segments, provides spreadsheet statistics and a dashboard specification, and delivers a concise decision report for the weekly review.

## 4. Ask → Need → Build

| What She Asked For | What She Actually Needs | What We Will Build |
| :--- | :--- | :--- |
| Real-time dashboard | Weekly visibility to act on recurring bottlenecks rather than chasing daily noise | Weekly compliance trend and segment views from the 4-week order dataset |
| Every late order across all stores | Clear identification of which clusters and hour bands are underperforming | Segment breakdown by city, cluster, hour band, and category highlighting the bottom cells |
| Riders added everywhere based on a city average | Targeted evidence of where capacity is lagging vs. where compliance already holds up | Ranked cluster–hour cells, category comparison, statistical summary of worst cells, and action report |

**Need Statement:** The Regional Operations Director needs to review sub-10-minute delivery compliance by dark-store cluster and hour band weekly so that she can direct riders, staffing, and promotion holds to the segments that need them and move toward the 80% target.

## 5. KPI Definition

| Field | Value |
| :--- | :--- |
| Name | Sub-10-Minute Compliance |
| Definition | Share of delivered orders completed in 10 minutes or less (`delivery_minutes <= 10`), excluding cancelled orders. |
| Question answered | What percentage of delivered orders meet the 10-minute SLA promise overall and across each segment? |
| Formula | `SUM(within_sla) * 100.0 / COUNT(delivery_minutes)` over delivered orders only, where `within_sla = 1` if `delivery_minutes <= 10` and `0` otherwise (`delivery_minutes` is non-NULL). |
| Counted on | Delivered orders only (`status = 'Delivered'`); cancelled orders have no delivery time and are excluded. |
| Date used | `order_date` (`2026-10-05` to `2026-11-01`). |
| Cut by | City, dark-store cluster, hour band (`Morning`, `Lunch`, `Afternoon`, `Evening`), and product category. |
| Target | At least `80%` compliance (`>= 80.00%`) in every cluster and every hour band. |
| Deadline | End of the next quarter. |
| Starting point | `79.01%` |
| Owner | Regional Operations Director |
| Source | `orders` table in `blinkit_sla.db` (joined to `dark_stores` and `hour_bands` where applicable). |

### SLA Boundary Note
Treating `delivery_minutes <= 10` as on time—rather than strictly `< 10`—must be written down explicitly because orders finishing at exactly 10 minutes sit right on the SLA boundary and materially change the compliance rate. Across all delivered orders in Part B Task 3(a), overall compliance is **79.01%** under `delivery_minutes <= 10` versus **57.75%** under `delivery_minutes < 10` (a 21.26 percentage-point difference), so changing or leaving that boundary ambiguous would shift the baseline and distort every target comparison.

## 6. Decision Log and Scope

### Decision Log
| Date | What Was Decided | Roles Agreed | Why It Matters |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | Set the SLA rule to `delivery_minutes <= 10` on delivered orders only, excluding cancelled orders. | Regional Operations Director, Data and Analytics Team, Operations Team | Fixes an unambiguous numerator and denominator aligned with the 10-minute promise and order-status records. |
| 2026-11-18 | Scope reporting to a weekly cadence segmented by cluster, hour band, and category rather than real-time monitoring. | Regional Operations Director, Rider-Fleet Lead, Dark-Store Managers, Category and Promotions Team | Matches weekly operational decision-making and isolates specific bottlenecks instead of relying on city-wide averages. |

### Out of Scope
- **Real-time streaming or live order-by-order dispatch screens:** The director acts on a weekly review cadence and does not need live minute-by-minute feeds.
- **Rider GPS telemetry, store-prep timestamps, or staffing/promotion cost modelling:** The simulated dataset has no rider location logs, prep-time splits, or cost/wage tables, so operational causes beyond the data are not inferred and financial ROI/budgets are not calculated.
