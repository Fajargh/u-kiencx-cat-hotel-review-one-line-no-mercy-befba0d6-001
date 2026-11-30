#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes a single merciless one-line hotel review, in a cat's voice, to
/output/entry.txt. The text is a fixed constant, so every run produces
byte-identical output.
"""

import os

# The review: one star, housekeeping sat on the bed, and the chef has the
# nerve to plate the cat's own food back as a tasting menu.
REVIEW = (
    "One star: the bed was perfect until housekeeping sat on it, "
    "and the chef serves my own food back to me as a tasting menu."
)


def main() -> None:
    # Gate check, mirroring the competition's sealed scorer: entry.txt must
    # be UTF-8 text of 1 to 159 characters, not only white space.
    if not 1 <= len(REVIEW) <= 159 or not REVIEW.strip():
        raise ValueError("review violates the 1-159 character gate")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
