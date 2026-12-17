#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes a single grandma-voice text message (at most 120 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only, no network.
"""

import os
import sys

ENTRY = (
    "Sweetie, the remote died so I watched the weather channel all day. "
    "It rained in Ohio. Pray for Ohio. Love, Grandma xx"
)


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
