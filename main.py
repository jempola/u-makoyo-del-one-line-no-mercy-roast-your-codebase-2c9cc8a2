#!/usr/bin/env python3
"""make.fun entry: One Line, No Mercy — Roast Your Codebase.

Writes a single roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic, offline. No input, no network.
"""

import os
import sys

LINE = (
    "Your 3,000-line utils.py imports itself, has a function called do_stuff(), "
    "and still carries a TODO from 2019 that just says 'fix later' "
    "— later has retired."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    text = LINE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, outside the 1-180 gate", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read it back: a truncated or mangled write must fail loudly here,
    # never reach the grader as a valid-looking file.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        print("read-back mismatch: entry.txt does not hold the roast line",
              file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
