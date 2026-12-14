#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Late Excuse".
The program writes exactly one line of UTF-8 text (96 characters),
no trailing newline, and makes it world-readable so the grader can
read it as a different user.
"""

import os

ENTRY = "My phone autocorrected my alarm to 9pm, so I woke up refreshed, confident, and three hours late."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# a single line, and not only whitespace. Fail loudly instead of
# writing an invalid entry.
assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
