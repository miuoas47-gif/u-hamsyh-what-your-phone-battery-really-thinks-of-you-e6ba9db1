#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins — one-line entry."""

import os
from pathlib import Path

LINE = (
    "I've watched you refresh a dead conversation 200 times — "
    "trust me, my charge isn't the only thing that isn't coming back."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "output.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
