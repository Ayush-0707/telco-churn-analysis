-- 1. Overall churn rate (Churn is 0 or 1, so the average is the churn share)
SELECT ROUND(AVG(Churn) * 100, 1) AS churn_rate_pct
FROM customers;
-- 2. Churn rate by contract type
SELECT Contract,
       COUNT(*) AS customers,
       ROUND(AVG(Churn) * 100, 1) AS churn_rate_pct
FROM customers
GROUP BY Contract
ORDER BY churn_rate_pct DESC;
-- 3. Churn rate by tenure bucket
SELECT CASE
         WHEN tenure <= 12 THEN '0-12'
         WHEN tenure <= 24 THEN '13-24'
         WHEN tenure <= 48 THEN '25-48'
         ELSE '49-72'
       END AS tenure_group,
       COUNT(*) AS customers,
       ROUND(AVG(Churn) * 100, 1) AS churn_rate_pct
FROM customers
GROUP BY tenure_group
ORDER BY MIN(tenure);
-- 4. Monthly revenue we lose from churned customers
SELECT ROUND(SUM(MonthlyCharges), 0) AS monthly_revenue_lost
FROM customers
WHERE Churn = 1;
-- 5. Churn rate by payment method
SELECT PaymentMethod,
       COUNT(*) AS customers,
       ROUND(AVG(Churn) * 100, 1) AS churn_rate_pct
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate_pct DESC;