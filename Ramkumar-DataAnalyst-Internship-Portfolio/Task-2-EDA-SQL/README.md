# TASK 2 — Exploratory Data Analysis (EDA) & Business Intelligence (Ready-to-Submit)

## Objective
Uncover patterns, trends, and relationships in the dataset and generate business insights using **visualization + SQL**.

## Dataset
This task uses the cleaned dataset created in Task 1.

- Input dataset: `data/cleaned_data.csv`

## Deliverables
- **EDA notebook:** `notebooks/TASK2_EDA_and_BI.ipynb`
- **Saved visualizations:** `outputs/figures/*.png`
- **SQL queries (7 business questions):** `sql/business_questions.sql`
- **SQL results (report-ready):** `outputs/sql_results.md`
- **Static dashboard mockup:** `outputs/dashboard_mockup.png`
- **Premium write-up:** `TASK2_COMPLETE_SOLUTION.md`

## How to Run
From the `task 02` folder:

```powershell
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\run_task2.py
```

Or run parts separately:

```powershell
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\eda_task2.py
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\sql_task2.py
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\dashboard_mockup.py
```

## Tools Used
- Python: pandas, matplotlib, seaborn
- SQL: SQLite (via Python `sqlite3`)
- Presentation: dashboard exported as PNG for PPT/Excel/Canva

## Report-ready line
> EDA revealed key trends and relationships that support data-driven business decision-making.
