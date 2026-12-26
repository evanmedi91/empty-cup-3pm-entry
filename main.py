#!/usr/bin/env python3
# Still Empty, Still Judging: the cup sends its 3 p.m. text.
# Rebuilt entry program; it emits exactly one message from the mug.
import os
from pathlib import Path

TEXT_MESSAGE = (
    "3 PM update: I'm still empty, the sink is winning, and I've started "
    "telling the other mugs you ghosted me for your water bottle."
)


def send_the_text() -> Path:
    sink_side = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    sink_side.mkdir(parents=True, exist_ok=True)
    delivered = sink_side / "entry.txt"
    delivered.write_text(TEXT_MESSAGE + chr(10), encoding="utf-8")
    return delivered


if __name__ == "__main__":
    send_the_text()
