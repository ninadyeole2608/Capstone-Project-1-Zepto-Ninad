
import pandas as pd
import numpy as np

def baseline(weekly, sku_id, week_no):
    history = weekly[
        (weekly["sku_id"] == sku_id) &
        (weekly["week_no"] >= week_no - 12) &
        (weekly["week_no"] < week_no) &
        (weekly["is_festive_week"] == 0)
    ]

    if len(history) < 4:
        return np.nan

    return history["weekly_units"].mean()


def festive_multipliers(weekly, sku_master, origin):
    history = weekly[weekly["week_no"] <= origin].copy()

    history["baseline"] = history.apply(
        lambda row: baseline(weekly, row["sku_id"], row["week_no"]),
        axis=1
    )

    history = history.merge(
        sku_master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    festive = history[
        (history["is_festive_week"] == 1) &
        (history["baseline"].notna()) &
        (history["baseline"] > 0)
    ].copy()

    festive["ratio"] = festive["weekly_units"] / festive["baseline"]

    return (
        festive.groupby(["category", "festival_label"])["ratio"]
        .mean()
        .to_dict()
    )

def make_forecast(weekly, sku_master, calendar, origin):
    multipliers = festive_multipliers(weekly, sku_master, origin)
    results = []

    for _, sku in sku_master.iterrows():
        sku_id = sku["sku_id"]
        category = sku["category"]

        base = baseline(weekly, sku_id, origin + 1)

        if pd.isna(base):
            continue

        for week_no in range(origin + 1, origin + 5):
            week = calendar[calendar["week_no"] == week_no].iloc[0]
            festival = week["festival_label"]

            if pd.isna(festival) or festival == "":
                multiplier = 1.0
            else:
                multiplier = multipliers.get(
                    (category, festival), 1.0
                )

            forecast_units = base * multiplier

            price = weekly.loc[
                weekly["sku_id"] == sku_id, "price_inr"
            ].iloc[-1]

            results.append({
                "sku_id": sku_id,
                "category": category,
                "week_no": week_no,
                "week_start": week["week_start"],
                "festival_label": festival,
                "baseline_units": base,
                "festive_multiplier": multiplier,
                "forecast_units": forecast_units,
                "forecast_value_inr": forecast_units * price
            })

    return pd.DataFrame(results)
