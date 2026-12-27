# E2 — Model Card: Zepto SKU-Level Demand Forecast

## Model overview
- **Purpose:** Forecast weekly SKU demand and estimated revenue for inventory planning.
- **Data:** Synthetic daily sales and calendar data, weeks 1–144; 33 SKUs, including 3 recently launched SKUs.
- **Forecast horizon:** Weeks 145–148.
- **Method:** Weekly aggregation, 12-week non-festive SKU baseline, category-level festival multipliers, and baseline × multiplier forecasts.
- **Cold-start method:** Two available non-festive weeks for each of SKU031–SKU033, with wide t-based uncertainty intervals.

## Backtest performance
Three rolling origins (weeks 94, 113 and 134), covering 360 eligible SKU-week observations:
- Overall model MAPE: **8.81%**, compared with **16.22%** for the no-uplift baseline.
- Festive MAPE: **10.39%**, compared with **28.17%** for no uplift.
- Non-festive MAPE: **7.69%**, equal to the no-uplift baseline.
- Mean relative error: **0.0192**; standard deviation: **0.1115**.
- Error observations within 1 SD: **66.94%**; within 2 SD: **96.94%**.
- Actual observations inside forecast intervals: **96.67%**.

## Drift risks and monitoring
1. **Festival behaviour changes:** Monitor festival-period MAPE; investigate if it exceeds 15%.
2. **Demand or category mix changes:** Monitor weekly category-level MAPE; investigate if it exceeds 15%.
3. **New SKU or sparse-history risk:** Monitor the number of eligible non-festive weeks; flag any SKU with fewer than 4 weeks and require review before relying on its forecast.

These thresholds are proposed monitoring triggers, not validated guarantees.

## Limitations
1. The dataset is synthetic and does not represent verified live Zepto sales.
2. Festival multipliers rely on only 2–3 historical occurrences per festival, limiting confidence in seasonal patterns.
3. Cold-start forecasts use only two non-festive observations per new SKU, producing wide uncertainty intervals. Backtest performance on established SKUs may not generalise to new SKUs.

## Intended use
Use forecasts as planning estimates, not automatic purchase orders. Validate stock, supplier capacity and actual demand before replenishment decisions.
