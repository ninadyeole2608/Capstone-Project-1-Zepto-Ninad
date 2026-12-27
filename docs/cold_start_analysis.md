# E3 — Cold-start SKU analysis

## Eligible history

| SKU | Category | Non-festive weeks | Baseline units/week |
|---|---|---:|---:|
| SKU031 | Sweets | 2 | 613.0 |
| SKU032 | Sweets | 2 | 505.5 |
| SKU033 | Diyas & Decor | 2 | 304.5 |

All three SKUs have fewer than four eligible non-festive weeks and are treated as cold-start SKUs.

## Forecast output

The file `outputs/forecast_cold_start.csv` contains 12 forecasts covering weeks 145–148.

Forecasts use each SKU's own non-festive baseline and the corresponding category-level festival multiplier. Uncertainty intervals are calculated using a 95% t-interval with 1 degree of freedom, based on two historical observations.

## Navratri reality check

| SKU | Week | APE |
|---|---:|---:|
| SKU031 | 143 | 13.68% |
| SKU031 | 144 | 6.51% |
| SKU032 | 143 | 21.56% |
| SKU032 | 144 | 20.27% |
| SKU033 | 143 | 17.51% |
| SKU033 | 144 | 8.81% |

Average APE across these six observations: **14.72%**.

The model underpredicted actual Navratri demand in all six comparisons.

## Trust assessment

These forecasts are low-confidence estimates because each SKU has only two eligible non-festive observations. The wide t-intervals reflect this uncertainty. The Navratri check is diagnostic rather than independent validation because category multipliers were estimated using data through week 144, including the Navratri observations. The dataset is synthetic, so results do not establish real Zepto demand.

