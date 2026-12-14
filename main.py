#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — a one-liner entry."""

import os
from pathlib import Path

ENTRY = "At 100% you ignore me, at 5% you suddenly believe in God."


def resolve_output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("./out")


def main() -> int:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write explicit bytes so the file is always UTF-8 with exactly one
    # trailing newline, independent of platform text-mode translation.
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
