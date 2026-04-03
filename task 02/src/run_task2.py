"""One-command runner for TASK 2 (EDA + SQL + Dashboard mockup)."""

from __future__ import annotations

from eda_task2 import main as eda_main
from sql_task2 import main as sql_main
from dashboard_mockup import main as dash_main


def main() -> int:
    eda_main()
    sql_main()
    dash_main()
    print("\nTASK 2 complete: figures + SQL results + dashboard mockup generated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
