# Data Quality Log

## Cleaning reconciliation

| Check | Rows affected | Evidence |
|---|---:|---|
| Original raw records | 30,374 | Raw CSV row count |
| Duplicate records removed | 50 | Duplicate check |
| Rows after duplicate removal | 30,324 | Clean CSV row count |
| Invalid or extreme units (>1000) blanked | 12 | Outlier check |
| Missing units_sold after cleaning | 254 | Null count |
| Distinct SKUs retained | 33 | SKU count |

## Treatment decisions

1. Duplicate records were removed to avoid double-counting.
2. Units sold above 1,000 were treated as invalid and changed to missing values.
3. Missing demand values were retained as blank rather than replaced with zero.
4. Selling prices were converted into numeric INR values.

## Why missing values were not replaced with zero

A blank value means the demand value is unknown or invalid. Zero means no units were sold. Replacing blanks with zero would invent sales information and could distort weekly demand averages.
