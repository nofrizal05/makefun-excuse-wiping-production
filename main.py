#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

A make.fun program/v1 entry. The program writes one line -- the excuse a
developer blurts out in the first second after deleting the production
database -- to /output/entry.txt, where the sealed gate checks it is UTF-8
text of 1 to 140 characters and the judge compares it against other entries.

Standard library only; fully deterministic: the same line every run.
"""

import os

EXCUSE = (
    "It said 'this will delete 4.2 million rows' and I clicked OK "
    "because I thought it was a cookie banner."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(EXCUSE) <= 140):
        raise ValueError(
            "excuse must be 1-140 characters, got %d" % len(EXCUSE)
        )
    if not EXCUSE.strip():
        raise ValueError("excuse must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
