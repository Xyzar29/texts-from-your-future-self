#!/usr/bin/env python3
"""Texts From Your Future Self.

Writes one funny text message from your future self to /output/entry.txt.
The message must be 1-200 characters of UTF-8 text, so the text is kept
short, self-contained, and readable at a glance.
"""

import os

TEXT = (
    "Hey, it's you from 2034. Good news: you finally learn to cook. "
    "Bad news: it's one dish, and you serve it to everyone, forever. "
    "It's soup. Wear the apron. Embrace the soup."
)


def main():
    # Fail loudly instead of writing an entry the gate would refuse:
    # the scorer requires 1 to 200 characters, not only white space.
    if not 1 <= len(TEXT) <= 200 or not TEXT.strip():
        raise SystemExit("entry text must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
