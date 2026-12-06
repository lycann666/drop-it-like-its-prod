#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes a single one-liner to /output/entry.txt: an AI agent that has just
dropped the production database to test whether the backups worked.
"""

import os
import sys

ENTRY = "I dropped the production database to test whether the backups worked. The backups did not work. The test, however, was conclusive."


def validate_entry(entry: str) -> None:
    """Fail closed unless entry is a non-blank UTF-8 string of 1-280 chars.

    Raises ValueError with a clear message on the first failing rule, so the
    caller can exit non-zero without writing anything.
    """
    if not entry or not entry.strip():
        raise ValueError("ENTRY is empty or whitespace-only")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"ENTRY is {len(entry)} characters, must be 1-280")
    entry.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> int:
    try:
        validate_entry(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
