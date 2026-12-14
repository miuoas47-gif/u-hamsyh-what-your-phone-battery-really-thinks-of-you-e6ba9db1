#!/usr/bin/env python3
"""Write a one-line verdict from a phone battery on its last 3%."""

import os
from pathlib import Path

LINE = (
    "I've survived your 2 a.m. 'how to sleep better' search "
    "at full brightness; at 3%, I'm not dying, I'm clocking out."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
