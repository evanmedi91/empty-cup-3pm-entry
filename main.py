"""Still Empty, Still Judging - one text for make.fun."""

import os
from pathlib import Path

LINE = (
    "3 PM update: I'm still empty, the sink is winning, and I've started "
    "telling the other mugs you ghosted me for your water bottle."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
