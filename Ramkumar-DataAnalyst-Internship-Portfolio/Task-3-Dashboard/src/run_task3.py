from __future__ import annotations

from pathlib import Path

import pandas as pd

from dashboard_mockup import main as build_dashboard_mockup
from kpis import DEFAULT_CHURN_INACTIVITY_DAYS, compute_kpis, format_kpis_markdown, parse_purchase_date
from segmentation import (
    add_customer_segments,
    format_segment_summary_markdown,
    save_segmentation_scatter,
    segment_summary,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "cleaned_data.csv"
CLUSTERED_PATH = PROJECT_ROOT / "data" / "clustered_data.csv"
OUT_DIR = PROJECT_ROOT / "outputs"
FIG_DIR = OUT_DIR / "figures"


def main() -> int:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Missing input dataset: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)
    df = parse_purchase_date(df)

    # 1) KPI summary
    kpis = compute_kpis(df, churn_inactivity_days=DEFAULT_CHURN_INACTIVITY_DAYS)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "kpi_summary.md").write_text(format_kpis_markdown(kpis), encoding="utf-8")

    # 2) Segmentation (deep-dive)
    df_seg, seg_info = add_customer_segments(df, n_clusters=3, random_state=42)
    df_seg.to_csv(CLUSTERED_PATH, index=False)

    summary = segment_summary(df_seg)
    (OUT_DIR / "segment_summary.md").write_text(format_segment_summary_markdown(summary), encoding="utf-8")

    save_segmentation_scatter(df_seg, FIG_DIR / "customer_segmentation_scatter.png")

    # 3) Static dashboard screenshot (submission-friendly)
    build_dashboard_mockup()

    print("\nTask 3 artifacts generated:")
    print("-", OUT_DIR / "kpi_summary.md")
    print("-", OUT_DIR / "segment_summary.md")
    print("-", FIG_DIR / "customer_segmentation_scatter.png")
    print("-", PROJECT_ROOT / "outputs" / "dashboard_mockup.png")
    print("-", CLUSTERED_PATH)

    print("\nSegmentation mapping (cluster -> segment):")
    for k, v in seg_info.cluster_to_segment.items():
        print(f"  {k}: {v}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
