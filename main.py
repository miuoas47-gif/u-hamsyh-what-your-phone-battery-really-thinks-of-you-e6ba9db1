#!/usr/bin/env python3
"""Write the battery's final verdict to entry.txt.

The line is a single sentence from a phone battery at 3%, judging its
owner by one recognisable everyday moment: texting "on my way" from
the couch.
"""

import os
from pathlib import Path

# "Last 3%" already says the power is nearly gone, so the line spends
# no words repeating it and lands straight on the owner's signature lie.
LINE = "Last 3%: just enough to text 'on my way' from your couch, your signature move."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
