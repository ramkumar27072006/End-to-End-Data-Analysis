from __future__ import annotations

from pathlib import Path

from build_ppt import main as build_ppt
from hypothesis_testing import OUT_PATH as HYP_OUT, main as run_hypothesis


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    PROJECT_ROOT.joinpath("outputs").mkdir(parents=True, exist_ok=True)

    run_hypothesis()
    build_ppt()

    print("\nTask 4 deliverables generated:")
    print("-", HYP_OUT)
    print("-", PROJECT_ROOT / "outputs" / "TASK4_Final_Presentation.pptx")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
