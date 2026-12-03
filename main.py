"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt.
"""

import os

ENTRY = (
    "Every building came with a second, smaller building for storing "
    "the metal pods required to reach the first one. One star: I would "
    "return, but apparently I must first find somewhere to park the pod."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 250):
        raise ValueError("entry must be 1 to 250 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    sentences = sum(text.count(mark) for mark in ".!?")
    if sentences > 2:
        raise ValueError("entry must be at most two sentences")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise ValueError("read-back mismatch")


if __name__ == "__main__":
    main()
