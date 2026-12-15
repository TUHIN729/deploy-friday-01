#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes a single original line to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Friday deploy: cocky at 5 p.m., archaeologist by midnight, "
    "excavating logs for the exact commit that killed dinner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
