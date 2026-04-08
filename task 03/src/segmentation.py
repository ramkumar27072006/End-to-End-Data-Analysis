from __future__ import annotations

from dataclasses import dataclass
import os
import warnings
from pathlib import Path


os.environ.setdefault("LOKY_MAX_CPU_COUNT", "1")

warnings.filterwarnings(
    "ignore",
    message=r"Could not find the number of physical cores.*",
    category=UserWarning,
)

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


@dataclass(frozen=True)
class SegmentationResult:
    n_clusters: int
    cluster_to_segment: dict[int, str]


SEGMENT_LABELS = ["Low spenders", "Medium spenders", "High-value customers"]


def add_customer_segments(
    df: pd.DataFrame,
    n_clusters: int = 3,
    random_state: int = 42,
) -> tuple[pd.DataFrame, SegmentationResult]:
    out = df.copy()

    if out.empty:
        out["Cluster"] = pd.Series(dtype="Int64")
        out["Segment"] = pd.Series(dtype="string")
        return out, SegmentationResult(n_clusters=n_clusters, cluster_to_segment={})

    required = ["Age", "Purchase_Amount"]
    for col in required:
        if col not in out.columns:
            raise KeyError(f"Missing required column: {col}")

    # Prepare features
    mask = out[required].notna().all(axis=1)
    features = out.loc[mask, required].copy()

    scaler = StandardScaler()
    X = scaler.fit_transform(features)

    kmeans = KMeans(n_clusters=n_clusters, random_state=random_state, n_init="auto")
    labels = kmeans.fit_predict(X)

    out.loc[mask, "Cluster"] = labels

    # Map cluster ids -> business-friendly segment labels based on mean purchase amount
    cluster_order = (
        out.loc[mask].groupby("Cluster")["Purchase_Amount"].mean().sort_values().index.astype(int).tolist()
    )
    label_pool = SEGMENT_LABELS[:n_clusters]
    cluster_to_segment = {cluster_id: label_pool[i] for i, cluster_id in enumerate(cluster_order)}

    out["Segment"] = out["Cluster"].map(cluster_to_segment)

    return out, SegmentationResult(n_clusters=n_clusters, cluster_to_segment=cluster_to_segment)


def segment_summary(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty or "Segment" not in df.columns:
        return pd.DataFrame(columns=["Segment", "customers", "orders", "revenue", "avg_order_value"])  # noqa: E501

    tmp = df.dropna(subset=["Segment"]).copy()

    summary = (
        tmp.groupby("Segment", as_index=False)
        .agg(
            customers=("Customer_ID", "nunique"),
            orders=("Customer_ID", "size"),
            revenue=("Purchase_Amount", "sum"),
            avg_order_value=("Purchase_Amount", "mean"),
            avg_age=("Age", "mean"),
        )
        .sort_values("revenue", ascending=False)
    )

    return summary


def save_segmentation_scatter(df: pd.DataFrame, out_path: Path) -> None:
    if df.empty or "Segment" not in df.columns:
        return

    tmp = df.dropna(subset=["Age", "Purchase_Amount", "Segment"]).copy()

    plt.figure(figsize=(7, 5))
    for segment, g in tmp.groupby("Segment"):
        plt.scatter(g["Age"], g["Purchase_Amount"], s=18, alpha=0.65, label=str(segment))

    plt.title("Customer Segmentation (KMeans)")
    plt.xlabel("Age")
    plt.ylabel("Purchase Amount")
    plt.legend(title="Segment")
    plt.tight_layout()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close()


def format_segment_summary_markdown(summary: pd.DataFrame) -> str:
    lines: list[str] = []
    lines.append("# Task 3 — Segmentation Summary")
    lines.append("")

    if summary.empty:
        lines.append("No segmentation output available.")
        return "\n".join(lines) + "\n"

    # Simple Markdown table rendering (no optional dependencies)
    cols = list(summary.columns)
    rows = summary.values.tolist()

    def fmt(v):
        if isinstance(v, (float, int)) and v is not None:
            return f"{v:,.2f}" if isinstance(v, float) else f"{v:,}"
        return str(v)

    lines.append("| " + " | ".join(cols) + " |")
    lines.append("| " + " | ".join(["---"] * len(cols)) + " |")
    for r in rows:
        lines.append("| " + " | ".join(fmt(v) for v in r) + " |")

    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    lines.append("- **High-value customers**: prioritize retention and loyalty.")
    lines.append("- **Low spenders**: focus on onboarding, bundles, and upsell paths.")

    return "\n".join(lines) + "\n"
