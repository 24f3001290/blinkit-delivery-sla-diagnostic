# AI-Assisted Workflow Log

## (i) Exact Prompt Used for Report Drafting
- **Task:** Draft the text of `docs/one_page_report.md` from the verified diagnostic numbers below for the regional operations review.
- **Context:** Blinkit SLA diagnostic across Mumbai and Bengaluru (`2026-10-05` to `2026-11-01`; 6,000 orders, 5,616 delivered, 384 cancelled; SLA rule `delivery_minutes <= 10` on delivered orders; target `80%`). Verified figures: overall compliance `79.01%` (`57.75%` if `< 10`), first 7 days `80.97%`, last 7 days `76.14%`, first day `76.5%`, last day `73.91%`, lowest day `72.86%` on `2026-10-31`; Mumbai `79.89%`, Bengaluru `78.14%`; worst cells `Whitefield - Lunch` `42.63%` (`n=251`, mean `11.07`, median `11`), `Andheri - Evening` `48.49%` (`n=332`, mean `11.95`, median `11`), `Koramangala - Evening` `59.54%`; `Thane - Morning` `93.4%` (`n=197`, mean `8.17`, median `8`); categories `Fruits & Vegetables` `62.4%`, `81.63%`, `Snacks & Beverages` `83.56%`, `84.57%`, `Dairy & Bread` `84.74%`.
- **Constraints:** Do not recompute or invent numbers; include every required section (`Headline`, `Audience & Timeline`, `Data Source & Period`, `Decision Required`, `What We Found`, `Evidence`, `Recommendation`, `Next Steps`, `Limitations`); keep total length under 350 words; state `"cause unknown"` wherever a cause is not in the data; note single-day noise (~200 delivered orders/day); start each recommendation with a verb tied to a specific cell, cluster, or category.
- **Format:** Clean Markdown suitable for `docs/one_page_report.md` with plain file paths (no hyperlinks).

## (ii) First-Draft Problems & Prompt Fixes
1. **Problem — Invented cause:** The initial draft claimed `Whitefield - Lunch` and `Andheri - Evening` dropped because of traffic congestion and rain during peak hours.
   - **Prompt fix:** Added an explicit constraint to state `"cause unknown"` wherever a cause is not in the data and never infer operational causes not present in the tables.
2. **Problem — Vague comparison & hype wording:** The initial draft described compliance as "plummeting dramatically" and said `Fruits & Vegetables` was "much lower than other items" without naming benchmarks.
   - **Prompt fix:** Required explicit numeric comparisons against named benchmarks (e.g., `80%` target, `80.97%` first-7-day baseline, `84.74%` `Dairy & Bread`) and banned hype/exaggerated phrasing.

## (iii) Validation Note
- **Title:** Blinkit Delivery SLA Diagnostic — Part D Report Validation
- **Sources:** `docs/requirements.md`, `blinkit_sla.db`, SQL outputs (`02_aggregation_joins.sql`, `03_segments.sql`, `04_trend.sql`), exported CSVs (`cluster_band_cells.csv`, `daily_compliance.csv`, `category_compliance.csv`, `kpi_summary.csv`, `focus_delivery_minutes.csv`), and the Part C `.xlsx` workbook.
- **AI usage:** Used a free AI chat assistant solely for drafting prose and structuring sections from verified figures; no recomputation was delegated to the model.
- **Manual checks actually performed:** Verified every percentage, count, mean, median, and date against SQL/CSV/`.xlsx` outputs, confirmed word count is within 350 words, checked all required section headings and verb-led recommendations, and verified `"cause unknown"` and daily-noise notes are present.
- **Changes made:** Replaced invented traffic/weather explanations with `"cause unknown"`, added exact comparison benchmarks and `n`/mean/median values, and trimmed prose to stay under 350 words.
- **Analysis limits:** Dataset is simulated for four weeks (`2026-10-05` to `2026-11-01`), excludes cancelled orders (`384`) from SLA compliance, contains no rider/weather/store-prep telemetry to explain causes, and reflects ~200 delivered orders per day on average.
