"""One-command runner for TASK 1 (Data Immersion & Wrangling).

Creates:
- data/raw/customer_purchases_raw.csv
- data/processed/customer_purchases_clean.csv
- data.csv (convenience copy of raw)
- cleaned_data.csv (convenience copy of processed)
"""

from __future__ import annotations

import shutil
from pathlib import Path

from clean_data import Paths, clean
from generate_raw_data import Config, build_raw_dataset


def main() -> int:
    project_root = Path(__file__).resolve().parents[1]

    raw_path = project_root / Paths.raw_path
    clean_path = project_root / Paths.clean_path

    raw_path.parent.mkdir(parents=True, exist_ok=True)
    clean_path.parent.mkdir(parents=True, exist_ok=True)

    df_raw = build_raw_dataset(Config(out_path=raw_path))
    df_raw.to_csv(raw_path, index=False)

    df_clean, _stats = clean(df_raw)
    df_clean.to_csv(clean_path, index=False)

    # Convenience copies (match common course/exam naming)
    shutil.copyfile(raw_path, project_root / "data.csv")
    shutil.copyfile(clean_path, project_root / "cleaned_data.csv")

    print(f"Raw     -> {raw_path}")
    print(f"Cleaned -> {clean_path}")
    print("Also wrote convenience files: data.csv, cleaned_data.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
