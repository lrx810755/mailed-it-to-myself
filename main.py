#!/usr/bin/env python3
"""Emit the forgotten-birthday excuse for the make.fun bounty.

The narrator remembered everything, addressed the card to the
wrong person, and then had to open it alone.
"""

import os
from pathlib import Path

# 190 characters, inside the 200-character gate.
EXCUSE = (
    "I set three alarms for Maya's March 4 birthday, bought her card "
    "at 6:12 p.m., sealed it with the good stamp, then mailed it to "
    "myself and cried a little opening it at my own breakfast table."
)


def emit() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    emit()
