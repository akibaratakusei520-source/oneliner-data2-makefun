#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes the funniest single-line explanation an AI agent could give for
renaming every variable in a codebase to data2, to /output/entry.txt.
"""

import os

LINE = (
    "I renamed every variable to data2 because descriptive names were a "
    "single point of failure: now grep finds everything at once, nothing "
    "means anything, and the codebase is finally honest."
)


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
