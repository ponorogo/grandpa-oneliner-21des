#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner: write one grandpa text to entry.txt.

The joke avoids the saturated field (autocorrect, Wi-Fi passwords, knees,
the good recliner, soup salt) and instead gives Grandpa a deadpan legal
defense. The edit sharpens the confession from an abstract cheat to a
specific, brazen one — he hid his opponent's queen while the man went for
pie — and cuts the explanatory "has expired, so" down to the flat fragment
"Statute of limitations.", which reads like a real text and lands harder.
The plastic trophy on the fridge stays as the final image, so the punch
still lands on the last words. The line is 140 characters, inside both
the 200-character gate and the short one-liner target.
"""

import os
import sys

LINE = (
    "Your uncle says I cheated at chess in 2019. True. "
    "Hid his queen while he got pie. Statute of limitations. "
    "Plastic trophy stays on my fridge."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
