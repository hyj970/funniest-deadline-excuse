#!/usr/bin/env python3
"""Write one funny deadline excuse to /output/entry.txt."""

import os

EXCUSE = (
    "My laptop died, my dog ate the charger, and my Wi-Fi filed for "
    "divorce - the deadline never stood a chance."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 120


def validate(excuse):
    """Validate the excuse line before writing it."""
    if not excuse:
        raise ValueError("excuse must not be empty")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")
    if len(excuse) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(excuse)} chars, over the {MAX_CHARS} limit"
        )
    excuse.encode("utf-8")  # must be plain UTF-8 text
    return excuse


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(validate(EXCUSE) + "\n")


if __name__ == "__main__":
    main()
