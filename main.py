#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Deterministic: the same line on every run, no randomness, no network,
no input besides this file.
"""

import os

LINE = (
    "You spend your whole life standing on ice \u2014 but you've never owned "
    "a single cube of it. Triple-filtered, hand-chipped, served in a glass "
    "with your name on it: Antarctica's first luxury ice."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"line is {len(text)} characters, must be 1-199")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
