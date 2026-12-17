SELECT segment, COUNT(*) AS n, SUM(visit) AS visitors,
SUM(conversion) AS buyers, AVG(visit) AS visit_rate,
AVG(conversion) AS conversion_rate, SUM(spend) AS total_revenue,
AVG(spend) AS revenue_per_customer FROM customers GROUP BY segment;