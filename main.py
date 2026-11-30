#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line entry writer.

Writes the final excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same line on every run.
"""
import os
import sys

LINE = "I fixed the bug by deleting the feature. No feature, no bug, no problem. You're welcome."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
