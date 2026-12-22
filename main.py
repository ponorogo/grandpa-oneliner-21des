#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun entry."""

import os
import sys
from pathlib import Path

LINE = (
    "Since 1994, I've anonymously mailed my brother a fruitcake every "
    "Christmas. Every July, he mails it back. Same fruitcake. "
    "$412 in postage."
)


def main() -> int:
    if not LINE or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single non-empty line")
    if len(LINE) > 200:
        raise ValueError("entry exceeds 200 characters")
    if len(LINE.encode("utf-8")) > 140:
        raise ValueError("entry exceeds 140 bytes")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
