#!/usr/bin/env python3
"""One Percent, One Last Line - one-liner for the make.fun bounty.

Final words from a dying phone that chooses comedy over a charger hunt.
"""
import os
from pathlib import Path

LINE = "At 1%, I'll text 'lol' to everything, screenshot nothing, and fade mid-scroll like a budget ghost."
LIMIT = 159


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
