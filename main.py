#!/usr/bin/env python3
"""Write one unsent line to your boss to the entry output file."""

import os
from pathlib import Path

LINE = (
    "You pinged 'quick question?' at 6:03 p.m. Friday, "
    "resurfaced Monday asking why it wasn't done: "
    "I'm your employee, not a snooze button with a salary."
)


def validate(line: str) -> None:
    """Check the entry gate plus the specific scene details.

    The gate is one line of 1 to 200 characters. On top of that, the
    joke only lands with its concrete details intact, so require the
    Friday ping, the quoted question, and the Monday follow-up, framed
    by the exact opening and closing words.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    for detail in ("6:03 p.m. Friday", "quick question?", "Monday"):
        if detail not in line:
            raise ValueError(f"line is missing specific detail: {detail}")
    if not line.startswith("You pinged"):
        raise ValueError("line must start with 'You pinged'")
    if not line.endswith("salary."):
        raise ValueError("line must end with 'salary.'")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
