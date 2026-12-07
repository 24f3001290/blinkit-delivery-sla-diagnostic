# Blinkit Delivery SLA Diagnostic

## Project Overview

This project focuses on analysing Blinkit's delivery performance in Mumbai and Bengaluru to understand why some orders are not being delivered within the promised 10-minute delivery time.

The main objective is to identify underperforming dark-store clusters, specific time periods, and product categories that contribute to delivery delays.

Using four weeks of simulated order data, this project will provide useful insights to help improve delivery performance and support better operational decisions.

**Note:** All data used in this project is simulated and does not represent actual Blinkit operations.

## Business Problem

The regional operations director currently receives only one weekly delivery compliance figure for each city. This makes it difficult to identify exactly which clusters and hours are facing delivery problems.

The project aims to move beyond city-wide averages and identify the specific areas that need operational attention.

## Project Objectives

- Analyse delivery performance across Mumbai and Bengaluru.
- Calculate Sub-10-Minute Delivery Compliance.
- Identify the three worst-performing operational segments.
- Compare delivery performance by cluster, hour band, and product category.
- Perform statistical analysis on the weakest segments.
- Develop a dashboard specification to present important findings.
- Provide actionable recommendations for improving delivery performance.

## KPI Definition

**KPI Name:** Sub-10-Minute Compliance

**Formula:**

(Number of delivered orders with delivery time ≤ 10 minutes / Total delivered orders) × 100

**Target:** At least 80% compliance in every cluster and every hour band.

Cancelled orders are excluded from the calculation.

## Tools and Technologies

- **Python:** Data generation and database creation.
- **SQLite:** Database management and SQL analysis.
- **Excel / Google Sheets:** Statistical analysis and calculations.
- **Tableau Public:** Dashboard development and visual analysis.
- **GitHub:** Project documentation and version control.

## Project Structure

The repository will be organised into the following sections:

- `docs/` – Requirements and project documentation.
- `data/` – SQLite database and generated data.
- `sql/` – SQL queries and analysis scripts.
- `exports/` – CSV files exported from the database.
- `analysis/` – Spreadsheet statistical analysis.
- `reports/` – Dashboard specification, findings, and final report.

## Project Parts

| Part | Description |
|---|---|
| Part A | Requirements and KPI Definition |
| Part B | SQL Analysis, Database Creation and CSV Exports |
| Part C | Spreadsheet Statistics and Validation |
| Part D | Dashboard Specification and Final Report |

## Expected Outcome

The final outcome will be a data-driven diagnostic report highlighting the weakest delivery segments and providing recommendations to help the regional operations director make better decisions about rider allocation, staffing, and promotions.

---

**Project:** Blinkit Delivery SLA Diagnostic  
**Project Type:** Data Analytics  
**Status:** In Progress
