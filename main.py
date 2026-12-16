#!/usr/bin/env python3
"""Write the one-line entry: why the temporary fix cannot be removed.

The joke's mechanics: a confession (sleep(2), added in March), named
dependents that grew around it (refunds, the fraud check), and a final
reframe that promotes the hack to infrastructure ("our timing model").
"""

import os
from pathlib import Path

LINE = (
    "I added sleep(2) 'temporarily' in March to dodge a checkout race; "
    "refunds and the fraud check now schedule around those two seconds, "
    "so removing the hack removes our timing model."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
