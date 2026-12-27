
import pandas as pd
import os

# Load original dataset
raw = pd.read_csv("data/raw_daily_sales.csv")

raw_rows = len(raw)

# 1. Remove exact duplicates
duplicates_removed = raw.duplicated().sum()
df = raw.drop_duplicates().copy()

# 2. Standardise SKU IDs
df["sku_id"] = df["sku_id"].astype(str).str.strip().str.upper()

# 3. Clean selling prices and convert to INR integers
df["price_inr"] = (
    df["selling_price"]
    .astype(str)
    .str.replace(r"[^0-9.]", "", regex=True)
)

df["price_inr"] = pd.to_numeric(
    df["price_inr"], errors="coerce"
).round().astype("Int64")

# 4. Convert units_sold to numeric
df["units_sold"] = pd.to_numeric(
    df["units_sold"], errors="coerce"
)

# Set values above 1000 to missing
outlier_count = (df["units_sold"] > 1000).sum()
df.loc[df["units_sold"] > 1000, "units_sold"] = pd.NA

# Select required columns
clean = df[[
    "sale_date",
    "sku_id",
    "units_sold",
    "price_inr"
]].copy()

# Save cleaned dataset
os.makedirs("data", exist_ok=True)
clean.to_csv("data/clean_daily_sales.csv", index=False)

# Reconciliation output
print("DATA CLEANING RECONCILIATION")
print("----------------------------")
print("Raw rows:", raw_rows)
print("Duplicates removed:", duplicates_removed)
print("Rows after cleaning:", len(clean))
print("Distinct SKUs:", clean["sku_id"].nunique())
print("Values above 1000 blanked:", outlier_count)
print("Total missing units_sold:", clean["units_sold"].isna().sum())
print("Cleaned file saved successfully!")
