#!/usr/bin/env python3
"""The 3AM Bounty Joke: writes one funny one-liner to /output/entry.txt.

Reads the entry line from line.txt beside this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_LEN = 140


def main() -> None:
    line = (HERE / "line.txt").read_text(encoding="utf-8").strip()
    # Enforce the bounty gate here: 1-140 UTF-8 characters, not only whitespace.
    if not line or len(line) > MAX_LEN:
        raise SystemExit(f"entry line invalid: {len(line)} characters")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
