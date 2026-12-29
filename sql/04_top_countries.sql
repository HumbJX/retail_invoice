-- Query 4: Top 10 countries by gross regular sales
SELECT
    country,
    COUNT(DISTINCT invoice) AS invoices_count,
    ROUND(SUM(line_total), 2) AS sales_amount
FROM transactions
WHERE is_cancelled = 0 AND is_adjustment = 0
GROUP BY country
ORDER BY sales_amount DESC
LIMIT 10;