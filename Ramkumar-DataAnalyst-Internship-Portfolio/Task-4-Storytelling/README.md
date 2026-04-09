# TASK 4 — Data Storytelling & Statistical Validation (Complete Solution)

This folder implements Task 4 from `60-days.pdf` (page 8):
- Craft a **business story** from Tasks 1–3 results
- Produce a **professional slide deck** (PowerPoint)
- Validate at least one key insight with **statistical hypothesis testing** (t-test / chi-square)

## What’s Included

- **Input data:**
  - `data/cleaned_data.csv`
  - `data/clustered_data.csv` (includes segmentation from Task 3)

- **Storytelling report:** `TASK4_COMPLETE_SOLUTION.md`
- **Hypothesis test report:** `outputs/hypothesis_test_report.md`
- **Final PPT deck (auto-generated):** `outputs/TASK4_Final_Presentation.pptx`
- **Supporting visuals (embedded into PPT):** `assets/figures/`

## Quickstart

From this folder:

1) Install requirements
- `python -m pip install -r requirements.txt`

2) Generate deliverables (report + PPT)
- `python src/run_task4.py`

## Notes on Statistical Validation

- The hypothesis test is designed to be **auditable**: it reports group sizes, group means, mean difference, p-value, and a 95% confidence interval.
- If you want to align the hypothesis to a specific “new strategy A/B” scenario, you can adapt the grouping column in `src/hypothesis_testing.py`.
