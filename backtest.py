
import pandas as pd
import numpy as np
import forecast

def run_backtest(weekly, sku_master, calendar, origins):

    results = []

    for origin in origins:

        predictions = forecast.make_forecast(
            weekly,
            sku_master,
            calendar,
            origin
        )

        actual = weekly[
            weekly["week_no"].between(origin + 1, origin + 4)
        ][["sku_id", "week_no", "weekly_units"]].copy()

        test = predictions.merge(
            actual,
            on=["sku_id", "week_no"],
            how="left"
        )

        test = test.rename(
            columns={"weekly_units": "actual_units"}
        )

        test["no_uplift_units"] = test["baseline_units"]

        test["model_ape"] = (
            abs(test["actual_units"] - test["forecast_units"])
            / test["actual_units"].replace(0, np.nan)
        ) * 100

        test["no_uplift_ape"] = (
            abs(test["actual_units"] - test["no_uplift_units"])
            / test["actual_units"].replace(0, np.nan)
        ) * 100

        test["origin_week"] = origin

        results.append(test)

    return pd.concat(results, ignore_index=True)
