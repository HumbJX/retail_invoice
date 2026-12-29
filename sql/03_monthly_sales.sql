-- Query 3: Monthly gross sales and unique invoice count
SELECT
    SUBSTR(invoice_date, 1, 7) AS month,
    ROUND(SUM(line_total), 2) AS sales_amount,
    COUNT(DISTINCT invoice) AS invoices_count
FROM transactions
WHERE is_cancelled = 0 AND is_adjustment = 0
GROUP BY month
ORDER BY month;