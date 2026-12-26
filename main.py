#!/usr/bin/env python3
"""One Percent, One Last Line - one-liner for the make.fun bounty.

Phone at 1%: dimming screen, last words, tell the charger it was never about the cable.
"""
import os
from pathlib import Path

LINE = 'Tell my charger I loved it, tell the group chat I saw everything, and dim the lights - I am going out at one percent.'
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
