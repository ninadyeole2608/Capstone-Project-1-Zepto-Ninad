
WITH sku_totals AS (
    SELECT
        sku_id,
        category,
        SUM(forecast_value_inr) AS revenue_4w
    FROM forecast_next4w
    GROUP BY sku_id, category
),

category_totals AS (
    SELECT
        category,
        SUM(revenue_4w) AS category_revenue
    FROM sku_totals
    GROUP BY category
),

ranked AS (
    SELECT
        s.sku_id,
        s.category,
        ROUND(s.revenue_4w, 2) AS revenue_4w,
        ROUND(
            100.0 * s.revenue_4w / c.category_revenue, 2
        ) AS category_share_pct,
        ROW_NUMBER() OVER (
            PARTITION BY s.category
            ORDER BY s.revenue_4w DESC
        ) AS sku_rank
    FROM sku_totals s
    JOIN category_totals c
        ON s.category = c.category
)

SELECT
    category,
    sku_rank,
    sku_id,
    revenue_4w,
    category_share_pct
FROM ranked
WHERE sku_rank <= 3
ORDER BY category, sku_rank;
