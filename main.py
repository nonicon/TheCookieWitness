"""The Cookie Witness: a one-line excuse for eating the last Christmas cookie.

Writes the entry line to entry.txt inside the output directory. The line is
fixed, so every run produces byte-identical output.
"""

import os
import sys

LINE = (
    "I had to eat the last Christmas cookie. "
    "It had witnessed me eat the other eleven."
)


def main() -> int:
    # The judging gate accepts between 1 and 120 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 120, "entry line is outside the gate length"
    assert LINE.strip(), "entry line must not be only whitespace"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Create the directory if needed; never remove it, as the grader mounts it.
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file is exactly the one judged line.
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
