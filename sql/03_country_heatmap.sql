SELECT
    country,
    channel,
    SUM(order_value) AS revenue
FROM master_ecommerce
GROUP BY country, channel
ORDER BY country, revenue DESC;