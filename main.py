#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With: one line, exact arithmetic.

Thirty-nine five-minute snoozes from 6:00 land precisely at 9:15, which
is when the calendar marks the sleeper deceased. The escalation is
counted, not approximate, so the punchline reads as a joke rather than
a maths error. The program writes that one line to entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "At 6:00 I snoozed 'five more minutes' 39 times; by 9:15 my "
    "calendar had marked me deceased."
)
GATE = 120
SNOOZES = 39
SNOOZE_MINUTES = 5


def validate(line: str) -> None:
    """Hold the line to the bounty gate: one line, at most 120 characters."""
    if not 1 <= len(line) <= GATE:
        raise ValueError(f"line is {len(line)} characters, gate is {GATE}")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    # 39 snoozes of five minutes from 6:00 is exactly 9:15.
    assert SNOOZES * SNOOZE_MINUTES == 195


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{GATE} characters")


if __name__ == "__main__":
    main()
