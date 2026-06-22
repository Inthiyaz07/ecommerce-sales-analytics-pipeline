SELECT Product,
SUM(Quantity * UnitPrice) AS Revenue
FROM sales
GROUP BY Product
ORDER BY Revenue DESC;