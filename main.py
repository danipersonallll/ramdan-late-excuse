#!/usr/bin/env python3
"""One late excuse you could actually send.

Believable first: left on time, keys in the one coat pocket
nobody ever checks. The protest is the seasoning, not the meal.
"""

import os

LINE = (
    "Sorry I'm late: I left on time, but my keys staged a protest "
    "and hid in the one coat pocket I never check."
)
LIMIT = 140


def send() -> None:
    """Write the excuse to entry.txt inside the limit."""
    if len(LINE) > LIMIT:
        raise ValueError(f"excuse {len(LINE)} chars, limit {LIMIT}")
    # Folder from the harness, house default otherwise.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    send()
