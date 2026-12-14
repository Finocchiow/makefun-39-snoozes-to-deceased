#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With entry: writes the one line to entry.txt in the output dir."""
import os
from pathlib import Path

LINE = "At 6:00 I snoozed 'five more minutes' 39 times; by 9:15 my calendar had marked me deceased."
GATE = 120

def main() -> None:
    assert 1 <= len(LINE) <= GATE, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")

if __name__ == "__main__":
    main()
