# AI Prompt Library

## D1 — Category and Festival Multiplier Calculation

### Task
Calculate the R2 baseline, R3 festive ratios and R4 category-festival multipliers for the SKU-level demand forecasting project.

### Context
Use these tables and columns only:

**weekly_demand**
- sku_id: TEXT
- week_no: INTEGER
- week_start: TEXT
- is_festive_week: INTEGER (0 = non-festive, 1 = festive)
- festival_label: TEXT
- weekly_units: REAL
- price_inr: INTEGER

**sku_master**
- sku_id: TEXT
- sku_name: TEXT
- category: TEXT
- launch_date: TEXT

The weekly_demand table is already cleaned and follows R1:
weekly_units = 7 × average of non-blank daily units_sold.

### Constraints
- Use only the columns listed.
- R2 baseline for SKU and week W is the mean weekly_units in weeks W-12 through W-1 where is_festive_week = 0.
- A SKU qualifies only if at least four non-festive weeks are available.
- R3 ratio = festive weekly_units divided by that SKU's R2 baseline.
- R4 multiplier = mean R3 ratio for each category and festival_label, using only qualifying SKUs and festive weeks with week_no <= origin.
- Do not use any week after the specified origin.
- Exclude missing or non-positive baselines from ratio calculations.
- Do not replace missing demand with zero.
- Do not aggregate category demand before calculating SKU-level baselines and ratios.
- List assumptions instead of guessing.
- If a result cannot be calculated, explain why.

### Format
Return:
1. Baseline table with sku_id, week_no, n_non_festive_weeks and baseline_units.
2. Ratio table with sku_id, category, week_no, festival_label and ratio.
3. Multiplier table with category, festival_label, qualifying_skus and multiplier.
4. SQL or pandas code used.
5. Validation checks for the origin cutoff, minimum four-week rule and missing values.

## D3 — Reusable Prompt Library Entry

### Name
Verified SKU Festive Multiplier Builder

### Use When
Calculating category-level festive multipliers for the Zepto synthetic demand forecasting project.

### Inputs
- Weekly table: {weekly_demand}
- SKU reference table: {sku_master}
- Forecast origin: {origin}
- Festival label: {festival_label}

### Prompt
Calculate R2 baselines, R3 SKU-level festive ratios and R4 category-festival multipliers using the supplied cleaned tables. Apply the 12-week lookback, exclude festive weeks from R2, require at least four qualifying non-festive weeks, and use no data after {origin}. Calculate SKU ratios before taking category-level means. Return reproducible SQL or pandas code, intermediate tables, final multipliers and validation checks. Use only the supplied columns and list assumptions instead of guessing.

### Check Before Sending
- [ ] Join SKU records using the cleaned SKU identifiers.
- [ ] Use weekly_demand rather than summing raw daily records.
- [ ] Exclude duplicate raw records by using the cleaned pipeline output.
- [ ] Exclude festive weeks from the R2 baseline.
- [ ] Apply the minimum four non-festive week rule.
- [ ] Calculate ratios per SKU before category aggregation.
- [ ] Exclude missing or non-positive baselines.
- [ ] Confirm no data after the origin is used.
- [ ] Do not replace missing units with zero.
- [ ] Verify the festival label and week number.

### Last Updated
2026-12-28
