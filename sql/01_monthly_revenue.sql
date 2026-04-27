SELECT
    transaction_year_month,
    SUM(order_value) AS total_revenue
FROM master_ecommerce
GROUP BY transaction_year_month
ORDER BY transaction_year_month;