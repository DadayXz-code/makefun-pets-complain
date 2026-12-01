#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh -- make.fun entry.

Writes one original one-line complaint, in a pet's voice, to entry.txt.
Python standard library only; the output is fully deterministic.

The line: a cat complains that its human filmed it sleeping, got
2 million views, and paid it exactly one treat.
"""

import os

LINE = "You filmed me sleeping, got 2 million views, and my cut was one treat. ONE."


def main() -> int:
    # Self-check against the competition gate: 1-140 UTF-8 characters.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line is outside the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
