-- Query 1: Overall reconciliation (sales vs cancellations vs adjustments)
SELECT
    CASE
        WHEN is_adjustment = 1 THEN 'adjustment'
        WHEN is_cancelled = 1 THEN 'cancelled'
        ELSE 'regular_sale'
    END AS row_type,
    COUNT(*) AS rows_count,
    ROUND(SUM(line_total), 2) AS total_amount
FROM transactions
GROUP BY row_type
ORDER BY total_amount DESC;