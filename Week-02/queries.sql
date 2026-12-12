-- Top 10 customers by total revenue
SELECT c.customer_id, c.customer_name, ROUND(SUM(o.sales),2) AS revenue
FROM orders o JOIN customers c ON o.customer_id=c.customer_id
GROUP BY c.customer_id,c.customer_name ORDER BY revenue DESC LIMIT 10;
-- Average order value
SELECT ROUND(AVG(order_total),2) AS average_order_value, COUNT(*) AS order_count
FROM (SELECT order_id,SUM(sales) AS order_total FROM orders GROUP BY order_id);
SELECT category, ROUND(SUM(sales),2) AS revenue, COUNT(*) AS line_count
FROM orders GROUP BY category ORDER BY revenue DESC;
SELECT order_id,category,sales,profit FROM orders WHERE profit>0 ORDER BY profit DESC LIMIT 10;
SELECT CASE WHEN profit<0 THEN 'Loss' WHEN profit=0 THEN 'Break even' ELSE 'Profit' END AS status,
COUNT(*) AS line_count FROM orders GROUP BY status;
