#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes the entry text to entry.txt in the output directory.
"""

import os
from pathlib import Path

TEXT = "Sorry I'm late: I left on time, but my keys staged a protest and hid in the one coat pocket I never check."

MAX_CHARS = 140


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
