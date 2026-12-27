# Zepto SKU-Level Demand Forecasting

## 1. Project Overview
This project builds a weekly SKU-level demand forecasting system using a synthetic quick-commerce sales dataset. It forecasts demand for 30 eligible SKUs over four future weeks and evaluates the model using historical backtesting.

**Important:** The dataset is synthetic and does not represent actual Zepto sales.

## 2. Dataset
- 33 total SKUs: 30 core SKUs and 3 recently launched SKUs.
- 144 historical weeks.
- Daily synthetic sales records.
- Forecast horizon: weeks 145–148.
- Three recently launched SKUs are treated as cold-start cases because they do not have sufficient baseline history.

## 3. Data Cleaning
The cleaning process:
- Removed duplicate records.
- Standardised SKU identifiers.
- Converted selling prices into numeric INR values.
- Treated units sold above 1,000 as missing values.
- Preserved missing demand values rather than replacing them with zero.

See `docs/data_quality_log.md`.

## 4. Forecasting Method
The forecasting approach uses:
- A 12-week rolling non-festive baseline.
- A minimum of four qualifying non-festive weeks.
- Category- and festival-level demand multipliers.
- Four-week SKU-level forecasts.
- Forecast value calculated using SKU price.

Cold-start SKUs without a valid baseline are excluded from the main forecast output.

## 5. Backtesting
The model was evaluated at historical origins:
- Week 94
- Week 113
- Week 134

The eligible backtest contains 360 rows.

## 6. Accuracy Results

| Evaluation | Festive model MAPE | No-uplift MAPE |
|---|---:|---:|
| Overall | 8.81% | 16.22% |
| Non-festive | 7.69% | 7.69% |
| Festive | 10.39% | 28.17% |

The festive model also achieved lower MAPE than the no-uplift baseline in all six product categories.

## 7. Uncertainty Analysis
- Mean relative error: 0.0192
- Standard deviation: 0.1115
- Within one standard deviation: 66.94%
- Within two standard deviations: 96.94%
- Historical actuals inside the 95% forecast band: 96.67% (348 of 360 rows)

These results describe historical synthetic backtesting and do not guarantee future coverage.

## 8. Repository Structure

- `data/` — raw, cleaned and reference datasets
- `sql/` — SQL queries
- `outputs/` — forecast, backtest and ranking outputs
- `docs/` — data quality documentation
- `clean_data.py` — data cleaning
- `forecast.py` — forecasting functions
- `backtest.py` — historical evaluation
- `run_sql.py` — SQL execution helper
- `generate_data.py` — synthetic data generator
- `AI_LOG.md` — AI usage disclosure

## 9. Limitations
- All sales data is synthetic.
- The model uses simple statistical baselines and historical festival ratios.
- Forecast performance on real operational data may differ.
- Cold-start SKUs require a separate approach.


## Reproducibility

### Requirements
- Python 3
- pandas
- numpy

Install dependencies:

    pip install pandas numpy

### Run the complete core pipeline

From the repository root, run:

    python reproduce.py

The script:
1. Generates the synthetic dataset.
2. Cleans daily sales.
3. Aggregates cleaned sales using sql/01_weekly_demand.sql.
4. Generates the four-week forecast.
5. Runs backtests at weeks 94, 113 and 134.

Reproduced outputs are saved under outputs/reproduced/ so the submitted analysis files remain unchanged.

Verified output sizes:
- Weekly demand: 4,332 rows.
- Main forecast: 120 rows.
- Backtest: 360 rows.

### Additional documentation
- ai/prompt_library.md — D1 and D3 prompt library.
- ai/draft_audit.md — D2 SQL audit.
- docs/decision_memo.md — E1 decision memo.
- docs/model_card.md — E2 model card.
- docs/cold_start_analysis.md — E3 cold-start analysis.
- AI_LOG.md — AI usage disclosure.

