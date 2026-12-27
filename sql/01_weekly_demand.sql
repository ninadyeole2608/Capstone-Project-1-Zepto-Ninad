
-- A2: Build weekly SKU-level demand by joining daily sales to the calendar

SELECT
    d.sku_id,
    c.week_no,
    c.week_start,
    c.is_festive_week,
    c.festival_label,
    ROUND(7.0 * AVG(d.units_sold), 2) AS weekly_units,
    MAX(d.price_inr) AS price_inr

FROM clean_daily_sales AS d

JOIN calendar AS c
    ON d.sale_date = c.date

GROUP BY
    d.sku_id,
    c.week_no,
    c.week_start,
    c.is_festive_week,
    c.festival_label

ORDER BY
    d.sku_id,
    c.week_no;
