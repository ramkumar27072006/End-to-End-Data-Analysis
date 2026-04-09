# ✅ TASK 2 — COMPLETE SOLUTION

## 📌 Title: Exploratory Data Analysis (EDA) & Business Intelligence

## 🎯 Objective
Uncover patterns, trends, and relationships in data and use **SQL + visualization** to generate business insights.

---

## 🔹 STEP 1: Descriptive Statistics & Univariate Analysis

### ✔ What was done
- Loaded the cleaned dataset (`data/cleaned_data.csv`).
- Produced summary statistics for numeric variables (central tendency + dispersion).
- Reviewed categorical distributions (e.g., Gender, Product_Category, Payment_Method).
- Visualized key distributions to detect skew, imbalance, and BI signals.

### 📊 Python (core EDA checks)
```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned_data.csv")

print(df.describe())
print(df["Gender"].value_counts())

plt.hist(df["Purchase_Amount"], bins=20)
plt.title("Purchase Amount Distribution")
plt.xlabel("Amount")
plt.ylabel("Frequency")
plt.show()

df["Gender"].value_counts().plot(kind="bar")
plt.title("Gender Distribution")
plt.show()
```

### 📌 Insight patterns (portfolio-ready)
- Purchase amounts typically show a **right-skewed** distribution: the majority of transactions cluster around mid-range values with fewer high spenders.
- Category and payment distributions provide early indicators of **product mix** and **payment preference**.

---

## 🔹 STEP 2: SQL for Business Questions (5–7 Questions)

### ✔ Requirement coverage
Answered **7 business questions** using SQL. The dataset is loaded into SQLite as a single table named `purchases`.

### 📁 SQL file
- `sql/business_questions.sql`

### ✅ Business Questions Answered
1. **Top 5 product categories by revenue**
2. **Monthly revenue trend**
3. **Customer count by gender (unique customers)**
4. **Average purchase amount by age group**
5. **Top 10 customers by total spending**
6. **Revenue share by payment method**
7. **Top 5 cities by revenue**

### 📌 BI insight patterns (example-ready)
- Revenue concentration typically appears in a few categories, supporting **prioritized merchandising**.
- Monthly revenue can reveal seasonal peaks that support **campaign planning**.
- Segment-level averages (age group / gender) support **targeted offers** and **channel strategy**.

---

## 🔹 STEP 3: Multivariate Analysis & Correlation

### ✔ Goal
Identify relationships between variables and validate assumptions (e.g., whether age meaningfully explains spending).

### 📊 Python (scatter + correlation)
```python
import matplotlib.pyplot as plt
import seaborn as sns

plt.scatter(df["Age"], df["Purchase_Amount"], alpha=0.4)
plt.xlabel("Age")
plt.ylabel("Purchase Amount")
plt.title("Age vs Purchase")
plt.show()

corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.title("Correlation Matrix")
plt.show()
```

### 📌 Interpretation template (professional wording)
- A weak correlation indicates the variable is **not a strong standalone predictor**, and segmentation should rely on multiple factors.
- Correlation heatmaps help spot redundancy and support **feature selection** in later modeling.

---

## 🔹 STEP 4: Static Dashboard Mock-up

### ✔ Requirement coverage
Created a static dashboard layout as a single image so it can be inserted into **PowerPoint / Excel / Canva**.

- Output: `outputs/dashboard_mockup.png`

### Suggested layout (matches rubric)
- **KPIs:** Total Revenue, Total Customers, Average Order Value, Monthly Growth %
- **Charts:** Monthly Sales Trend, Revenue by Category, Customer Segmentation (Gender), Correlation (numeric)

---

## 📦 FINAL DELIVERABLES

### GitHub-ready contents
- EDA notebook: `notebooks/TASK2_EDA_and_BI.ipynb`
- SQL queries: `sql/business_questions.sql`
- SQL results report: `outputs/sql_results.md`
- Visualizations: `outputs/figures/*.png`
- Dashboard image: `outputs/dashboard_mockup.png`

### One-command run
```powershell
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\run_task2.py
```

---

## 🎥 LinkedIn Video (5–7 min) — Speaking Outline
1. Dataset overview (columns + what it represents)
2. Key descriptive statistics and what they imply
3. Visual insights (distribution + imbalance)
4. SQL insights (top categories, monthly trend, segments)
5. Multivariate findings + correlation interpretation
6. Dashboard walkthrough (KPIs + charts)

---

## 🎯 FINAL OUTPUT SUMMARY
- Dataset explored deeply (univariate + multivariate)
- 7 business questions answered using SQL
- Trends and relationships identified
- Static dashboard mockup prepared for presentation

---

## 🧠 Premium submission line
> EDA revealed key trends and relationships that support data-driven business decision-making.
