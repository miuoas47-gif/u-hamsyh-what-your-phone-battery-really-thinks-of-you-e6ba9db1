#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins — a one-line entry."""

import os
from pathlib import Path

ENTRY = "I warned you at 20%, 10%, and 5%; at 1%, this isn't my sudden death — it's the documentary you directed all day."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
