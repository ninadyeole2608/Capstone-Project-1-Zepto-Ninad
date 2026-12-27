# D2 — Audit of the Supplied AI Draft

## Objective

The supplied SQL draft attempts to calculate 2024 Diwali-week uplift by category. It was executed against the raw project tables. A corrected calculation was then run against the cleaned `weekly_demand` table.

## 1. Defects found and evidence

### Defect 1 — Raw SKU identifiers do not match the SKU master

**Evidence:** The raw table contains 96 distinct SKU identifier variants. An exact left join to `sku_master` finds 2,149 raw rows without a matching SKU master record.

**Problem:** The draft uses an exact inner join on raw `sku_id`. Lowercase and trailing-space identifiers are silently excluded.

**Fix:** Standardise SKU identifiers during Part A cleaning and use the cleaned weekly table.

### Defect 2 — Duplicate daily records inflate demand

**Evidence:** The raw dataset contains 50 exact duplicate rows.

**Problem:** The draft sums raw daily units without removing these duplicates first.

**Fix:** Drop exact duplicate records before creating the clean daily table. Use the resulting weekly_demand table.

### Defect 3 — Entry-error values are included

**Evidence:** There are 12 raw units_sold values above 1,000.

**Problem:** These values are known entry errors under the assignment rules. The draft includes them in its SUM.

**Fix:** Blank values above 1,000 during cleaning. The cleaned dataset contains 254 blank units_sold values in total: 242 originally blank values and 12 values blanked as entry errors.

### Defect 4 — Festive weeks are included in the baseline

**Evidence:** The draft's base CTE filters week_no BETWEEN 83 AND 94 but has no condition `is_festive_week = 0`.

**Problem:** R2 requires a non-festive baseline. The draft averages festive and non-festive category totals together.

**Fix:** Filter `is_festive_week = 0` when calculating each SKU's R2 baseline.

### Defect 5 — Category aggregation happens before SKU-level ratios

**Evidence:** The draft groups raw demand by category and week in its first CTE. It calculates one category-level baseline, rather than a baseline for each SKU.

**Problem:** R3 is a SKU-level festive ratio. R4 averages those qualifying SKU ratios by category and festival label. A ratio of aggregated category totals is not equivalent.

**Fix:** Calculate each SKU's baseline and festive ratio first, then group ratios by category and festival label.

### Defect 6 — The minimum four-week qualification rule is missing

**Evidence:** The draft's base CTE has no count of qualifying non-festive weeks and no `HAVING COUNT(...) >= 4`.

**Problem:** R2 requires at least four non-festive weeks. The draft does not enforce this condition.

**Fix:** Count qualifying non-festive weeks per SKU and retain only SKUs with at least four.

## 2. Raw-data checks

| Check | Result |
|---|---:|
| Raw rows | 30,374 |
| Distinct raw SKU identifier variants | 96 |
| Exact duplicate rows | 50 |
| Rows not matching SKU master | 2,149 |
| Units above 1,000 | 12 |
| Originally blank units | 242 |
| Blank units after cleaning | 254 |

## 3. Before-and-after results

The supplied draft produced:

| Category | Draft uplift |
|---|---:|
| Beverages | 1.12 |
| Diyas & Decor | 1.49 |
| Dry Fruits | 1.64 |
| Snacks | 1.36 |
| Staples | 1.02 |
| Sweets | 1.48 |

The corrected query, using the cleaned weekly_demand table, produced:

| Category | Qualifying SKUs | Corrected uplift |
|---|---:|---:|
| Beverages | 5 | 1.096 |
| Diyas & Decor | 5 | 2.280 |
| Dry Fruits | 5 | 1.664 |
| Snacks | 5 | 1.442 |
| Staples | 5 | 1.073 |
| Sweets | 5 | 1.631 |

## 4. Corrected SQL logic

The corrected calculation uses the following sequence:

1. Calculate each SKU's average non-festive weekly demand over weeks 83–94.
2. Require at least four qualifying weeks.
3. Join the SKU baseline to its festive week 95 demand.
4. Calculate the SKU-level festive ratio.
5. Average the ratios by category.

The executable corrected SQL is the query used for the Part D audit in the project notebook. Its result is shown in the table above.

## 5. Explanation

The values differ because the draft uses raw daily records, category-level totals and a baseline that does not exclude festive weeks. The corrected calculation uses cleaned weekly demand, applies the four-week eligibility rule and averages SKU-level ratios, as required by R2, R3 and R4.

## 6. Audit conclusion

The supplied draft should not be used for forecasting. Its aggregation level and baseline rules do not match the assignment definitions. The corrected results are based on the cleaned synthetic dataset and should not be interpreted as actual Zepto demand.
