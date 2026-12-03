#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single original one-liner to the output path given by the
ENTRY_OUTPUT environment variable (default /output/entry.txt).

The line: a driver confesses to the GPS that they are lost, and the GPS
answers like a weary therapist. The joke is the role reversal in the
last three words: the machine that is supposed to know where we are
is the one relieved by a little honesty.
"""

import os

ENTRY_LINE = "I told the GPS I was lost and it said, 'Finally, some honesty.'"


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
