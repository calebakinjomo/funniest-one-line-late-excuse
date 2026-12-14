#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse".
The program writes exactly one line of UTF-8 text (96 characters),
no trailing newline, and makes it world-readable so the grader can
read it as a different user.
"""

import os
from pathlib import Path

ENTRY = "My phone autocorrected my alarm to 9pm, so I woke up refreshed, confident, and three hours late."


def validate_entry(text):
    """Check the entry against the gate before writing it.

    The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    a single line, and not only whitespace. Fail loudly instead of
    writing an invalid entry. A function (not module-level asserts) so
    the check survives -O and can be reused by tests.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main():
    validate_entry(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
