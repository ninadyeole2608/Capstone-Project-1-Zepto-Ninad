# AI Usage Log

## Project
Zepto SKU-Level Demand-Forecasting Capstone

## AI assistance used

| Area | AI assistance | Human verification |
|---|---|---|
| Data cleaning | Helped explain pandas cleaning steps and error handling. | Checked row counts, duplicates, missing values and outliers. |
| SQL | Helped develop weekly demand aggregation and SKU ranking queries. | Executed queries and checked output rows and values. |
| Forecasting | Helped explain rolling baselines and festive multipliers. | Tested forecast outputs and checked cold-start SKUs. |
| Backtesting | Helped implement historical forecast evaluation and APE. | Verified 360 eligible rows across the three required origins. |
| Accuracy analysis | Helped calculate MAPE and uncertainty bands. | Checked results and saved the output CSV files. |
| Debugging | Helped identify and correct a missing cold-start exclusion in make_forecast(). | Updated the permanent Python file and verified 120 forecast rows. |

## Limitations
- The dataset is synthetic and does not represent actual Zepto sales.
- AI-generated suggestions and code were checked by running the project scripts and inspecting outputs.
- Final interpretations should be treated as analysis of the synthetic dataset, not actual business performance.

## Responsibility
The project author is responsible for understanding, checking and explaining the submitted code and results.


## Part D — AI-assisted audit

| Task | Tool | What was asked | What was checked | What was changed |
|---|---|---|---|---|
| D1 | ChatGPT | Draft a structured prompt for R2, R3 and R4. | Checked table names, column types, lookback rules, eligibility and origin cutoff against the assignment. | Added the verified prompt to `ai/prompt_library.md`. |
| D2 | ChatGPT | Identify defects in the supplied SQL draft and prepare corrected logic. | Executed the draft and corrected query in SQLite; checked duplicate count, SKU join mismatches, outliers and uplift results. | Documented six defects and the before-and-after uplift results in `ai/draft_audit.md`. |
| D3 | ChatGPT | Create a reusable multiplier prompt. | Checked that its checklist covers the defects identified in D2. | Added the reusable entry to `ai/prompt_library.md`. |

## Analysis limits

The dataset is synthetic and cannot establish actual Zepto sales, customer behaviour, stock availability, competitor activity or operational causes. The model's accuracy on this dataset does not guarantee accuracy on live sales. The category and festival multipliers are based on a limited number of historical festival occurrences.
