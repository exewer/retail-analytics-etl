-- Run against output/retail.db using a SQLite client.
-- Top products by revenue; integer cents preserve exact monetary totals.
SELECT product, SUM(quantity) AS units,
       SUM(quantity * unit_price_cents) AS revenue_cents
FROM sales
GROUP BY product
ORDER BY revenue_cents DESC, product;

-- Average order value in EUR.
SELECT ROUND(AVG(quantity * unit_price_cents) / 100.0, 2) AS average_order_eur
FROM sales;

-- Monthly revenue and order volume.
SELECT substr(order_date, 1, 7) AS month, COUNT(*) AS orders,
       SUM(quantity * unit_price_cents) AS revenue_cents
FROM sales
GROUP BY 1
ORDER BY 1;
