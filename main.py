#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single-sentence apology, from the housecat, for knocking a full
cup of coffee onto the keyboard -- while taking no real blame at all.

Pure standard library. Deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "Sorry your coffee is on the keyboard, but you left it in the one "
    "sunny square I own, and I do not share."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    # Gate self-check: UTF-8, 1-200 characters, not only whitespace.
    if not text or len(text) > 200:
        print(f"entry fails length gate: {len(text)} chars", file=sys.stderr)
        return 1
    # One single sentence: exactly one sentence-ending period, at the end,
    # and no other sentence terminators anywhere in the line.
    if text.count(".") != 1 or not text.endswith("."):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    if any(mark in text for mark in ("?", "!")):
        print("entry contains an extra sentence terminator", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
