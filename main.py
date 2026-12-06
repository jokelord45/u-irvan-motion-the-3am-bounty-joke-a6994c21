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


def load_line() -> str:
    """Read the entry line, stripped of surrounding whitespace."""
    return (HERE / "line.txt").read_text(encoding="utf-8").strip()


def validate(line: str) -> None:
    """Enforce the bounty gate: 1-140 UTF-8 characters, not only whitespace."""
    if not line:
        raise SystemExit("entry line invalid: empty")
    if line != line.strip():
        # load_line() already strips; this guards future callers.
        raise SystemExit("entry line invalid: leading/trailing whitespace")
    if len(line) > MAX_LEN:
        raise SystemExit(f"entry line invalid: {len(line)} characters")


def main() -> None:
    line = load_line()
    validate(line)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
