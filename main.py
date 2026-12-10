#!/usr/bin/env python3
"""Write the one-line make.fun entry to /output/entry.txt."""

from pathlib import Path
import sys

LINE = (
    "Your session expired; please log in again and meet the blank document "
    "that replaced the version of you who had ideas."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 199


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters long")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not contain only whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"Invalid entry: {exc}", file=sys.stderr)
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
