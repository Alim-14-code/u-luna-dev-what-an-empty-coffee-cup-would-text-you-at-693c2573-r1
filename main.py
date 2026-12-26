#!/usr/bin/env python3
"""Write the entry text to output file."""

import os

TEXT = (
    "You've refreshed your inbox 14 times hoping for good news. "
    "I've sat empty since noon doing the same. "
    "It's 3pm: coffee is my unread message. Deliver it."
)

def validate(text: str) -> None:
    length = len(text)
    if length < 1 or length > 160:
        raise ValueError(f"Text must be 1-160 characters, got {length}")


def main():
    validate(TEXT)
    # Try /output first, fall back to ./output
    paths = ["/output/entry.txt", "./output/entry.txt"]
    output_path = None

    for p in paths:
        try:
            os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
            with open(p, "w") as f:
                f.write(TEXT)
            output_path = p
            break
        except OSError:
            continue

    if output_path is None:
        raise RuntimeError("Could not write to any output path")

    length = len(TEXT)
    print(f"Wrote {length} characters to {output_path}")


if __name__ == "__main__":
    main()
