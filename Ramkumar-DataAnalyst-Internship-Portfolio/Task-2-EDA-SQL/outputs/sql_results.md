# TASK 2 — SQL Results (Business Intelligence)

Data source: `data/cleaned_data.csv` loaded into SQLite as table `purchases`.

## Q1. Q1) Top 5 product categories by revenue

| Product_Category | total_revenue |
| --- | --- |
| Grocery | 14283.07 |
| Fashion | 13595.48 |
| Home | 13564.22 |
| Books | 12704.27 |
| Electronics | 12505.32 |

## Q2. Q2) Monthly revenue trend

| month | revenue |
| --- | --- |
| 2024-01 | 3063.9 |
| 2024-02 | 3742.71 |
| 2024-03 | 3031.52 |
| 2024-04 | 3852.95 |
| 2024-05 | 3488.19 |
| 2024-06 | 2363.18 |
| 2024-07 | 3178.52 |
| 2024-08 | 4013.94 |
| 2024-09 | 3389.85 |
| 2024-10 | 3703.93 |
| 2024-11 | 4385.73 |
| 2024-12 | 3090.2 |
| 2025-01 | 2366.95 |
| 2025-02 | 2087.03 |
| 2025-03 | 3892.81 |
| 2025-04 | 3972.39 |
| 2025-05 | 3075.26 |
| 2025-06 | 3487.05 |
| 2025-07 | 3103.95 |
| 2025-08 | 2657.12 |
| 2025-09 | 3292.77 |
| 2025-10 | 3343.15 |
| 2025-11 | 2602.18 |
| 2025-12 | 3829.04 |

## Q3. Q3) Customer count by gender (unique customers)

| Gender | total_customers |
| --- | --- |
| Male | 477 |
| Female | 437 |
| Unknown | 29 |

## Q4. Q4) Average purchase amount by age group

| Age_Group | avg_purchase |
| --- | --- |
| Teen | 87.5 |
| Young | 83.97 |
| Adult | 82.91 |
| Senior | 66.37 |

## Q5. Q5) Top 10 customers by total spending

| Customer_ID | total_spent |
| --- | --- |
| 193876 | 388.81 |
| 117599 | 354.82 |
| 126646 | 331.03 |
| 120240 | 294.83 |
| 159693 | 286.59 |
| 159604 | 279.97 |
| 149733 | 269.27 |
| 183225 | 257.78 |
| 141860 | 252.9 |
| 165457 | 252.49 |

## Q6. Q6) Revenue share by payment method

| Payment_Method | revenue | revenue_share_pct |
| --- | --- | --- |
| UPI | 17625.34 | 22.31 |
| Cash | 16073.99 | 20.34 |
| Card | 15790.98 | 19.98 |
| Wallet | 15692.63 | 19.86 |
| NetBanking | 13831.38 | 17.5 |

## Q7. Q7) Top 5 cities by revenue

| City | total_revenue |
| --- | --- |
| Chennai | 9457.01 |
| Bengaluru | 9205.99 |
| Ahmedabad | 9084.61 |
| Kolkata | 8923.64 |
| Mumbai | 8846.94 |
