-- TASK 2 — Business Questions (SQLite)
-- Table: purchases
-- Source: data/cleaned_data.csv

-- Q1) Top 5 product categories by revenue
SELECT
  Product_Category,
  ROUND(SUM(Purchase_Amount), 2) AS total_revenue
FROM purchases
GROUP BY Product_Category
ORDER BY total_revenue DESC
LIMIT 5;

-- Q2) Monthly revenue trend
SELECT
  strftime('%Y-%m', Purchase_Date) AS month,
  ROUND(SUM(Purchase_Amount), 2) AS revenue
FROM purchases
GROUP BY month
ORDER BY month;

-- Q3) Customer count by gender (unique customers)
SELECT
  Gender,
  COUNT(DISTINCT Customer_ID) AS total_customers
FROM purchases
GROUP BY Gender
ORDER BY total_customers DESC;

-- Q4) Average purchase amount by age group
SELECT
  Age_Group,
  ROUND(AVG(Purchase_Amount), 2) AS avg_purchase
FROM purchases
GROUP BY Age_Group
ORDER BY avg_purchase DESC;

-- Q5) Top 10 customers by total spending
SELECT
  Customer_ID,
  ROUND(SUM(Purchase_Amount), 2) AS total_spent
FROM purchases
GROUP BY Customer_ID
ORDER BY total_spent DESC
LIMIT 10;

-- Q6) Revenue share by payment method
SELECT
  Payment_Method,
  ROUND(SUM(Purchase_Amount), 2) AS revenue,
  ROUND(100.0 * SUM(Purchase_Amount) / (SELECT SUM(Purchase_Amount) FROM purchases), 2) AS revenue_share_pct
FROM purchases
GROUP BY Payment_Method
ORDER BY revenue DESC;

-- Q7) Top 5 cities by revenue
SELECT
  City,
  ROUND(SUM(Purchase_Amount), 2) AS total_revenue
FROM purchases
GROUP BY City
ORDER BY total_revenue DESC
LIMIT 5;
