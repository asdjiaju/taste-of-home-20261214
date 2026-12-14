"""Taste of home, one line one trick.

Puts entry.txt in MAKEFUN_OUTPUT_DIR (default /output) for the grader.
"""

import os
from pathlib import Path

TRICK = (
    "Taste of home is one trick: fry the garlic until it almost "
    "burns, then stop one second before your mother would shout."
)


def serve() -> Path:
    assert len(TRICK) <= 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    dish = folder / "entry.txt"
    dish.write_text(TRICK, encoding="utf-8")
    return dish


if __name__ == "__main__":
    print(serve())
