#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt.

The line is built around things only the Moon would notice: it still pulls
Earth's tides four billion years on, the brief human visits left footprints
in its dust, and then came silence — capped with a deadpan star rating, as
befits a review.
"""

import os

# The entry: a single English line, at most 140 characters.
LINE = (
    "I still pull your tides, four billion years on; you came, "
    "left footprints in my dust, never called. Earth: three stars."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}: {line}")


if __name__ == "__main__":
    main()
