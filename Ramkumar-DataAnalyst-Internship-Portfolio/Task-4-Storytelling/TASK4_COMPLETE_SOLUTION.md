# ✅ TASK 4 — COMPLETE SOLUTION (Premium Submission)

## Title
**Data Storytelling & Statistical Validation**

## Objective (per `60-days.pdf`, page 8)
Synthesize insights from Tasks 1–3 into a business narrative and validate a key claim using statistical testing.

---

## STEP 1 — Craft the Data Story (Business Story Framework)

### 1) Problem Statement
The company wants to understand customer behavior and improve revenue performance through data-driven targeting, retention, and campaign planning.

### 2) Data Overview
- Dataset: customer purchase transactions
- Size: **945 rows × 13 columns** (clustered dataset, includes segmentation columns)
- Core fields used: `Age`, `Gender`, `Product_Category`, `Payment_Method`, `Purchase_Amount`, `Purchase_Date`
- Segmentation fields (Task 3): `Cluster`, `Segment`

### 3) Key Findings (Tasks 2 & 3)
This project consistently observes:
- A strong concentration in the **Young** cohort (**45.5%** of customers), indicating the core demand base.
- **Seasonality / peaks**: the highest-revenue month is **2024-11** with **₹4,385.73** revenue.
- **Top revenue driver**: **Grocery** is the top category by revenue (**₹14,283.07**).
- **Revenue concentration**: **High-value customers** contribute **31.71%** of total revenue while being **148** customers (vs. 385 low spenders, 412 medium spenders).
- Low-spending segments represent an opportunity for **upsell / cross-sell** and improved onboarding.

### 4) Insights (Business Meaning)
- Revenue concentration implies retention is high ROI: losing high-value customers has outsized impact.
- Category and month patterns provide direct levers for campaign timing and merchandising.
- Segment-aware marketing reduces wasted spend compared to uniform promotions.

### 5) Recommendations (Actionable)
- Launch a tiered **loyalty program** for high-value customers (points, early access, perks).
- Create **personalized offers** by segment and category affinity (bundles and thresholds).
- Run **seasonal campaigns** aligned to historically high-revenue months and top categories.
- Monitor churn using an inactivity window and implement reactivation flows.

### 6) Conclusion
Data-driven insights enable smarter targeting and resource allocation, improving customer engagement and revenue outcomes.

---

## STEP 2 — Final Presentation (PPT Content)

A complete slide deck is generated as:
- `outputs/TASK4_Final_Presentation.pptx`

It follows the required 11-slide structure:
1. Title
2. Objective
3. Dataset overview
4. Data cleaning
5. EDA insights
6. SQL insights
7. Deep dive analysis
8. Dashboard overview
9. Hypothesis testing
10. Recommendations
11. Conclusion

---

## STEP 3 — Hypothesis Testing (Statistical Validation)

### Hypothesis (Example aligned to available data)
**Business question:** Do customers using one payment method spend more per order than another?

**Test used:** Welch’s two-sample t-test on `Purchase_Amount`.

- **H₀ (Null):** Mean purchase amount is the same across the two groups.
- **H₁ (Alternative):** Mean purchase amount differs across the two groups.

### Decision rule
- If `p < 0.05` → reject H₀ (statistically significant difference)
- If `p ≥ 0.05` → fail to reject H₀ (no statistically significant evidence)

### Report output
The full statistical output (group sizes, means, p-value, 95% CI) is written to:
- `outputs/hypothesis_test_report.md`

### Summary of results (from the generated report)

- Comparison: **Payment_Method=Card** vs **Payment_Method=Cash**
- Mean(Card) = **₹84.44**, Mean(Cash) = **₹82.01**
- p-value = **0.6129** (α = 0.05) → **Fail to reject H₀**

**Business conclusion:** In this dataset, there is no statistically significant evidence that Card purchases have a different average order value than Cash purchases.

**Bonus line (use this in your PPT):**
> Statistical validation ensures that insights are reliable and not due to random variation.

---

## STEP 4 — Deliverables

- Final PPT: `outputs/TASK4_Final_Presentation.pptx`
- Hypothesis testing report: `outputs/hypothesis_test_report.md`

---

## LinkedIn Video (7–10 min) Outline

1. Problem statement and objective
2. EDA + SQL highlights (top categories, monthly trend)
3. Segmentation deep dive (what segments mean)
4. Dashboard KPIs and how filters change interpretation
5. Hypothesis test: what was tested, p-value, and business meaning
6. Recommendations and impact
