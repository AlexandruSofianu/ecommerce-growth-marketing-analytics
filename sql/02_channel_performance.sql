SELECT
    channel,
    COUNT(transaction_id) AS total_orders,
    SUM(order_value) AS revenue,
    AVG(order_value) AS avg_order_value
FROM master_ecommerce
GROUP BY channel
ORDER BY revenue DESC;