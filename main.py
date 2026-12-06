#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Prints the review to stdout and writes it to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

import os

SENTENCE = (
    "Two stars: the crater-view table is magnificent, the freeze-dried "
    "duck is forgivable, but charging $12,000 to fly the leftovers home "
    "is the first time a doggy bag has needed a launch window."
)


def main() -> None:
    # One fixed sentence: the file written is identical on every run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
