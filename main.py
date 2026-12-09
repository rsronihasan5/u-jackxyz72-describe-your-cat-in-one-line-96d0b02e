#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes a single line (<=200 characters) describing one cat to
/output/entry.txt. Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "My one-eyed rescue Tom has claimed my warm laptop keyboard as his "
    "throne and types gibberish into my work chats every day."
)


def main() -> None:
    # Self-check: the kit gates on one line of 1-200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write exactly one line, no trailing newline issues: the line itself,
    # written as-is. The gate counts characters 1-200; this is 122.
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
