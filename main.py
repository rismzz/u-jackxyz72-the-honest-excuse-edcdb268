#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline to entry.txt.

The confession is specific and small: the work was made to *look*
finished early in the week, and that small lie made asking for help
harder than missing the deadline. Deterministic, standard library
only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Honestly? On Tuesday I made the spreadsheet look finished instead "
    "of finishing it, and by Thursday I was too committed to that lie "
    "to ask for help — so the deadline did what I wouldn't."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters")


if __name__ == "__main__":
    main()
