# Blinkit Delivery SLA Diagnostic — Dashboard & Story Specification

## 1. Worksheet Specifications (Tableau Public)

### W1 Daily Trend
- **Data source:** `daily_compliance.csv`
- **Columns shelf:** `order_date` (chronological days across `2026-10-05` to `2026-11-01`)
- **Rows shelf:** `AVG(compliance_pct)` (or `compliance_pct`)
- **Marks card:** Line mark; single consistent colour; labels shown on annotated points
- **Filters / Sorts:** Ordered by `order_date` ascending (`2026-10-05` to `2026-11-01`); unfiltered
- **Annotations:**
  - *Point annotation* on lowest day (`2026-10-31`): `"Lowest compliance day: 72.86% on 2026-10-31"`
  - *Area annotation* over last 7 days (`2026-10-26` to `2026-11-01`): `"Last 7 days compliance: 76.14% (vs. 80.97% in first 7 days)"`
- **Displayed values:**
  - First day (`2026-10-05`): `76.5`
  - Last day (`2026-11-01`): `73.91`
  - Lowest day (`2026-10-31`): `72.86`

### W2 Cluster-Band Cells
- **Data source:** `cluster_band_cells.csv`
- **Columns shelf:** `AVG(compliance_pct)` (or `compliance_pct`)
- **Rows shelf:** `cell_label`
- **Marks card:** Bar mark; highlight colour on the three bottleneck cells (`rank_overall` 1–3) and grey on all other cells; mark labels shown
- **Filters / Sorts:** Sorted by `compliance_pct` ascending; receives dashboard City filter
- **Annotations:** None
- **Displayed values (three highlighted cells):**
  - `Whitefield - Lunch`: `42.63`
  - `Andheri - Evening`: `48.49`
  - `Koramangala - Evening`: `59.54`

### W3 Worst N
- **Data source:** `cluster_band_cells.csv`
- **Columns shelf:** `AVG(compliance_pct)` (or `compliance_pct`)
- **Rows shelf:** `cell_label`
- **Marks card:** Bar mark; highlight colour; mark labels shown
- **Parameter & Filter / Sort:**
  - Parameter: `Worst N` — Integer, Current value: `3`, Allowable range: `3` to `7` (step `1`)
  - Filter: Top-and-Bottom filter on `cell_label` set to Bottom `Worst N` by `compliance_pct` ascending
  - Sort: `compliance_pct` ascending
  - Edition note: Built in Tableau Public using an integer parameter (`3`–`7`) driving a Bottom-N filter on `cell_label`
- **Annotations:** None
- **Displayed values:**
  - At `N = 3`: `Whitefield - Lunch` (`42.63`), `Andheri - Evening` (`48.49`), `Koramangala - Evening` (`59.54`)
  - At `N = 5`: `Whitefield - Lunch` (`42.63`), `Andheri - Evening` (`48.49`), `Koramangala - Evening` (`59.54`), plus the next two lowest-compliance cells in `cluster_band_cells.csv` sorted ascending
  - After clicking `Whitefield - Lunch` in `W2`: shows that one cell — `Whitefield - Lunch` (`42.63`)

### W4 Category
- **Data source:** `category_compliance.csv`
- **Columns shelf:** `AVG(compliance_pct)` (or `compliance_pct`)
- **Rows shelf:** `category`
- **Marks card:** Bar mark; `Fruits & Vegetables` highlighted in one colour and the other four categories in grey; mark labels shown
- **Filters / Sorts:** Sorted by `compliance_pct` ascending; all five categories displayed
- **Annotations:** None
- **Displayed values (all five categories):**
  - `Fruits & Vegetables`: `62.4`
  - Fourth-lowest category: `81.63`
  - `Snacks & Beverages`: `83.56`
  - Second-highest category: `84.57`
  - `Dairy & Bread`: `84.74`

### W5 Big Numbers
- **Data source:** `kpi_summary.csv`
- **Columns shelf:** KPI fields / text columns
- **Rows shelf:** Enlarged KPI text measures
- **Marks card:** Text mark, enlarged font size, mark labels shown
- **Filters / Sorts:** Unfiltered single-row summary
- **Annotations:** None
- **Displayed values:**
  - Overall compliance: `79.01`
  - First 7 days: `80.97`
  - Last 7 days: `76.14`

---

## 2. Dashboard Assembly & Interactivity

- **Fixed size:** `1200 × 768`
- **Title text box:** `"Blinkit Delivery SLA Diagnostic — Mumbai & Bengaluru (2026-10-05 to 2026-11-01)"`
- **Arrangement order:** Title & City filter at top → `W5 Big Numbers` → `W1 Daily Trend` → `W2 Cluster-Band Cells` → `W3 Worst N` → `W4 Category`
- **City filter reach & rationale:** The `city` filter is shown on the dashboard and applied to **`W2` only**. It cannot reach `W1`, `W4`, or `W5` because `daily_compliance.csv`, `category_compliance.csv`, and `kpi_summary.csv` do not have a `city` column. It is deliberately excluded from `W3` (even though `W3` uses `cluster_band_cells.csv`) because filtering a lowest-`N` view by city would show fewer than `N` bars (or that city's subset) instead of the overall lowest `N` cells.
- **Click-to-filter setting:** Dashboard Filter Action from source `W2 Cluster-Band Cells` to target `W3 Worst N` on **Select** (click). Clicking `Whitefield - Lunch` in `W2` filters `W3` to `Whitefield - Lunch` (`42.63`).

---

## 3. Five-Point Story

1. **Point 1:** *Caption:* `"Overall compliance is 79.01%, slipping from 80.97% in the first 7 days to 76.14% in the last 7 days."` *View:* `W5 Big Numbers` and `W1 Daily Trend`. *Annotation:* `"Last 7 days compliance: 76.14% (vs. 80.97% in first 7 days)"`.
2. **Point 2:** *Caption:* `"Three cells fall below 60% compliance: Whitefield - Lunch (42.63%), Andheri - Evening (48.49%), and Koramangala - Evening (59.54%)."` *View:* `W2 Cluster-Band Cells` and `W3 Worst N` (`N = 3`). *Annotation:* Highlighted bottom three cells (`42.63`, `48.49`, `59.54`).
3. **Point 3:** *Caption:* `"Whitefield - Lunch is the single lowest cell at 42.63% compliance across 251 delivered orders."` *View:* `W3 Worst N` filtered by clicking `Whitefield - Lunch` on `W2`. *Annotation:* `"Filtered to Whitefield - Lunch: 42.63%"`.
4. **Point 4:** *Caption:* `"Fruits & Vegetables sits at 62.4% compliance compared with 84.74% for Dairy & Bread and 83.56% for Snacks & Beverages."` *View:* `W4 Category`. *Annotation:* `Fruits & Vegetables` (`62.4`) highlighted against `81.63`, `83.56`, `84.57`, and `84.74`.
5. **Point 5:** *Caption:* `"Setting Worst N to 5 highlights the bottom 5 cells against the 80% target while overall compliance stands at 79.01%."` *View:* `W3 Worst N` (`N = 5`) with `W5 Big Numbers`. *Annotation:* `"Worst N parameter = 5 (range 3–7)"`.
