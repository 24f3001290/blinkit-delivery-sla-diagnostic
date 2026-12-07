# Blinkit Delivery SLA Diagnostic

## Part A – Requirements & KPI Definition

## 1. Project Overview

Blinkit's regional operations director has noticed that the percentage of orders delivered within the promised 10-minute window is declining in Mumbai and Bengaluru.

Currently, the director receives only one weekly city-wide compliance figure. This does not identify which dark-store clusters, operating hours, or product categories are contributing to delays.

The purpose of this project is to analyse four weeks of simulated order data, identify the weakest operational segments, and provide actionable recommendations to improve delivery compliance.

The analysis will focus on weekly reporting rather than real-time monitoring.

## 2. Stakeholder Grid

| Stakeholder | Interest | Influence | Quadrant | Action |
|---|---|---|---|---|
| Regional Operations Director | Cares a lot | Can change, approve or block the work | Manage Closely | Review requirements, validate findings and approve operational decisions. |
| Dark-Store Managers | Cares a lot | Can change, approve or block the work | Manage Closely | Share cluster-level operational insights and act on identified bottlenecks. |
| Rider-Fleet Lead | Cares a lot | Can change, approve or block the work | Manage Closely | Review rider allocation and recommend changes during problematic hours. |
| Data and Analytics Team | Cares a lot | Cannot change, approve or block the work | Keep Informed | Validate the data, SQL calculations and KPI accuracy. |
| Finance Team | Cares less | Can change, approve or block the work | Keep Satisfied | Provide budget-related input for additional riders or staffing. |
| Category and Promotions Team | Cares a lot | Cannot change, approve or block the work | Keep Informed | Review category-level delays and understand when promotions may need adjustment. |
| Customer Support Team | Cares less | Cannot change, approve or block the work | Monitor | Monitor customer complaints and communicate relevant operational feedback. |

### Official Number Owners

- The Data and Analytics Team is responsible for maintaining the accuracy of official delivery-time and compliance calculations.
- The Operations Team is responsible for the operational order-status records used to distinguish delivered and cancelled orders.
- The Regional Operations Director owns the operational target and final performance review.

The calculated KPI must match the official delivered-order records and the agreed SLA definition.

## 3. Stakeholder Questions and Playback

### Rewritten Questions

**Question 1: Original – "Do you want a bar chart or a line chart?"**

Rewritten question: What information would help you identify the clusters and operating hours that are contributing most to delivery delays?

Why the original question was poor: It focuses on chart preferences instead of understanding the business problem.

**Question 2: Original – "Should it be real-time?"**

Rewritten question: How frequently do you need delivery performance information to make effective staffing and rider-allocation decisions?

Why the original question was poor: It assumes that real-time information is necessary without understanding the decision frequency.

**Question 3: Original – "Do you need every late order listed?"**

Rewritten question: What level of detail would help you identify recurring delivery problems and decide where operational changes are required?

Why the original question was poor: It focuses on displaying individual records rather than identifying meaningful patterns.

### Playback

The director initially requested a real-time dashboard showing every late order across all stores. However, after understanding her requirements, the actual need is to identify which dark-store clusters and operating hours are consistently underperforming. She needs a weekly view that helps her decide where to add riders or staff and where to hold back new-customer promotions. Therefore, this project will build a diagnostic analysis using four weeks of simulated order data, segment delivery compliance by city, cluster, hour band and category, and highlight the three weakest operational segments. The final output will include a dashboard specification and an actionable decision report.

## 4. Ask → Need → Build

| What the director asked for | What she actually needs | What we will build |
|---|---|---|
| A real-time dashboard | Weekly information to identify operational problems | A weekly delivery compliance dashboard |
| Every late order across all stores | Identification of the weakest clusters and hours | Cluster and hour-band segmentation |
| A single city-wide compliance figure | A detailed comparison of operational segments | Compliance analysis by city, cluster, hour band and category |
| More riders everywhere | Evidence of where additional riders are required | Identification of the three worst-performing segments |
| Information about delivery performance | A measurable improvement target | KPI tracking against the 80% compliance target |

### Need Statement

The Regional Operations Director needs to identify underperforming dark-store clusters and operating hours every week so that she can allocate riders and staff effectively and improve delivery compliance.

## 5. KPI Definition

### KPI: Sub-10-Minute Compliance

| Field | Definition |
|---|---|
| Name | Sub-10-Minute Compliance |
| Definition | Percentage of delivered orders completed within or exactly at the 10-minute delivery promise. |
| Question Answered | What percentage of delivered orders are completed within the promised 10 minutes? |
| Formula | (Number of delivered orders with delivery_minutes <= 10 / Total number of delivered orders) × 100 |
| Counted On | Delivered orders only. Cancelled orders are excluded because they have no delivery time. |
| Date Used | order_date |
| Cut By | City, dark-store cluster, hour band and product category |
| Target | At least 80% compliance in every cluster and every hour band |
| Deadline | End of the next quarter |
| Starting Point | Pending Part B Task 3(a). To be filled with the computed overall compliance percentage. |
| Owner | Regional Operations Director |
| Source | orders table in blinkit_sla.db |

### SLA Boundary Note

The SLA definition uses delivery_minutes <= 10 rather than delivery_minutes < 10. An order delivered in exactly 10 minutes must count as on time because it meets the promised delivery deadline.

The distinction is important because including orders delivered in exactly 10 minutes changes the overall compliance percentage.

- Compliance using <= 10: To be filled using Part B Task 3(a).
- Compliance using < 10: To be filled using Part B Task 3(a).

Both figures will be calculated using SQL in Part B and added here to demonstrate why the boundary rule matters.

## 6. Decision Log

| Date | Decision | Roles Agreed | Why It Matters |
|---|---|---|---|
| 18-11-2026 | Use weekly reporting instead of real-time monitoring. | Regional Operations Director and Data Analyst (based on the project brief) | The director cannot act on daily information, so weekly reporting is sufficient. |
| 18-11-2026 | Define an on-time delivery as delivery_minutes <= 10 and exclude cancelled orders. | Regional Operations Director and Data Analyst (based on the fixed KPI requirements) | Ensures consistent compliance calculations and prevents incorrect denominators. |
| 18-11-2026 | Analyse performance by cluster, hour band and category. | Regional Operations Director and Data Analyst (based on the project brief) | Helps identify specific operational bottlenecks instead of relying on city-wide averages. |

## 7. Out of Scope

1. **Real-time dashboard refresh:** The director only needs weekly reporting and cannot take action on daily updates.

2. **Individual customer-level investigation:** The objective is to identify recurring patterns across operational segments rather than investigate every individual late order.

3. **Live rider tracking:** The simulated dataset does not contain rider GPS or movement information, so live rider tracking cannot be analysed.

4. **Actual staffing and rider cost optimisation:** The dataset does not contain salary, rider availability or staffing cost information. Therefore, the project can identify where resources may be needed but cannot calculate an exact staffing budget.

## 8. Project Scope Summary

This project will analyse four weeks of simulated Blinkit order data from Mumbai and Bengaluru, covering 5 October 2026 to 1 November 2026.

The analysis will:

- Measure overall delivery compliance against the 10-minute SLA.
- Compare compliance across cities and dark-store clusters.
- Identify the weakest cluster and hour-band combinations.
- Analyse category-level delivery performance.
- Examine daily compliance trends.
- Calculate statistical measures for the three worst-performing segments.
- Provide dashboard specifications and operational recommendations.

The final goal is to help the regional operations director make evidence-based decisions and work towards achieving at least 80% delivery compliance in every cluster and hour band.
