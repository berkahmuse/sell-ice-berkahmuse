#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry for @berkahmuse.

Writes a single pitch line (<=199 characters) to /output/entry.txt.
Deterministic: no network, no randomness, no environment input.
The line is a fixed constant, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "You sleep on it, slide on it, and propose on it \u2014 "
    "but you've never owned it. This cube is hand-chipped, "
    "numbered, and comes with a deed: the first property in Antarctica."
)

MAX_CHARS = 199


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
