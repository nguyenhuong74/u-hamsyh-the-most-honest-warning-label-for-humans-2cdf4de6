#!/usr/bin/env python3
"""Write a one-line warning label for a human being."""

import os

LABEL = (
    "Warning: Battery not included; runs on caffeine, deadlines, "
    "and pretending it read the instructions."
)


def main() -> None:
    assert LABEL.strip(), "label must not be only whitespace"
    assert "\n" not in LABEL and "\r" not in LABEL, "label must be one line"
    assert len(LABEL.split()) <= 25, "label must be at most 25 words"
    assert 1 <= len(LABEL) + 1 <= 180, "output must be 1-180 characters"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
