#!/usr/bin/env python3
"""Write the battery's one-line verdict to entry.txt.

Construction: the 20%/10%/5% warning countdown sets up the battery as a
weary witness, the procrastination-video title names the owner's habit,
and the deadpan congratulations at 3% delivers the verdict — the one
thing they finally finished was the video (and the battery).
"""

import os
from pathlib import Path

LINE = (
    "You ignored my 20%, 10%, and 5% warnings to finish a video called "
    "'Why You Procrastinate,' so at 3%, congratulations on finally "
    "finishing something."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
