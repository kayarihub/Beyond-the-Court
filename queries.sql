SELECT market, COUNT(*) AS games, ROUND(SUM(revenue),2) AS revenue, ROUND(100.0*SUM(attendance)/SUM(capacity),2) AS occupancy FROM games GROUP BY market ORDER BY revenue DESC;
SELECT weekend,premium,ROUND(AVG(attendance),0) AS avg_attendance,ROUND(AVG(price),2) AS avg_price FROM games GROUP BY weekend,premium;
