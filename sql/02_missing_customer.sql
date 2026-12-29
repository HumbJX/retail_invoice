SELECT 
    CASE 
        WHEN CUSTOMER_ID IS NULL THEN 'NO_CUSTOMER_ID'
        ELSE 'HAS_CUSTOMER_ID'
        END AS customer_status,
        COUNT(*) AS rows_count,
        ROUND(SUM(line_total),2) as sales_amount
FROM transactions
WHERE is_cancelled = 0 AND is_adjustment = 0
GROUP BY customer_status;    
