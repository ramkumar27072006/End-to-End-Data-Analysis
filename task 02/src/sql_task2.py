"""TASK 2 — SQL for Business Questions (SQLite).

Loads `data/cleaned_data.csv` into an in-memory SQLite database and executes
7 business questions (queries are also provided in `sql/business_questions.sql`).

Outputs:
- outputs/sql_results.md (results in a report-friendly format)
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass(frozen=True)
class Paths:
    data_path: Path = Path("data/cleaned_data.csv")
    sql_path: Path = Path("sql/business_questions.sql")
    out_md: Path = Path("outputs/sql_results.md")


def load_into_sqlite(df: pd.DataFrame) -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")

    # Ensure Purchase_Date is stored in ISO format for SQLite date functions
    if "Purchase_Date" in df.columns:
        df = df.copy()
        df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"], errors="coerce").dt.strftime("%Y-%m-%d")

    df.to_sql("purchases", conn, if_exists="replace", index=False)
    return conn


def split_sql_statements(sql_text: str) -> list[str]:
    stmts: list[str] = []
    current: list[str] = []
    for line in sql_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("--") or stripped == "":
            current.append(line)
            continue
        current.append(line)
        if stripped.endswith(";"):
            stmts.append("\n".join(current).strip())
            current = []

    if current and "".join(current).strip():
        stmts.append("\n".join(current).strip())
    return [s for s in stmts if "SELECT" in s.upper()]


def statement_title(stmt: str) -> str:
    # Extract the last comment block right above the SELECT
    lines = stmt.splitlines()
    comments = [l.strip()[2:].strip() for l in lines if l.strip().startswith("--")]
    return comments[-1] if comments else "Business question"


def run_queries(conn: sqlite3.Connection, sql_text: str) -> list[tuple[str, pd.DataFrame]]:
    out: list[tuple[str, pd.DataFrame]] = []
    for stmt in split_sql_statements(sql_text):
        title = statement_title(stmt)
        # Remove comments before executing
        executable = "\n".join([l for l in stmt.splitlines() if not l.strip().startswith("--")]).strip()
        executable = executable.rstrip(";")
        df_res = pd.read_sql_query(executable, conn)
        out.append((title, df_res))
    return out


def to_markdown_report(results: list[tuple[str, pd.DataFrame]]) -> str:
    def df_to_md_table(df: pd.DataFrame) -> str:
        # Minimal Markdown table renderer (avoids optional 'tabulate' dependency)
        safe = df.copy()
        safe.columns = [str(c) for c in safe.columns]
        safe = safe.fillna("")
        safe = safe.astype(str).replace({"\n": " "}, regex=True)

        headers = "| " + " | ".join(safe.columns) + " |"
        sep = "| " + " | ".join(["---"] * len(safe.columns)) + " |"

        rows: list[str] = []
        for _, row in safe.iterrows():
            cells = [str(v).replace("|", "\\|") for v in row.tolist()]
            rows.append("| " + " | ".join(cells) + " |")

        return "\n".join([headers, sep] + rows)

    lines: list[str] = []
    lines.append("# TASK 2 — SQL Results (Business Intelligence)")
    lines.append("")
    lines.append("Data source: `data/cleaned_data.csv` loaded into SQLite as table `purchases`.")
    lines.append("")

    for i, (title, df_res) in enumerate(results, start=1):
        lines.append(f"## Q{i}. {title}")
        lines.append("")
        if df_res.empty:
            lines.append("No rows returned.")
        else:
            lines.append(df_to_md_table(df_res))
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    paths = Paths()
    df = pd.read_csv(paths.data_path)
    conn = load_into_sqlite(df)

    sql_text = paths.sql_path.read_text(encoding="utf-8")
    results = run_queries(conn, sql_text)

    paths.out_md.parent.mkdir(parents=True, exist_ok=True)
    paths.out_md.write_text(to_markdown_report(results), encoding="utf-8")

    print("Wrote:", paths.out_md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
