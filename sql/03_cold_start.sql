SELECT
    w.sku_id,
    s.category,
    COUNT(w.weekly_units) AS non_festive_weeks,
    ROUND(AVG(w.weekly_units), 2) AS baseline_units
FROM weekly_demand AS w
JOIN sku_master AS s
    ON w.sku_id = s.sku_id
WHERE w.week_no BETWEEN 133 AND 144
  AND w.is_festive_week = 0
  AND w.weekly_units IS NOT NULL
GROUP BY w.sku_id, s.category
HAVING COUNT(w.weekly_units) < 4
ORDER BY w.sku_id;
