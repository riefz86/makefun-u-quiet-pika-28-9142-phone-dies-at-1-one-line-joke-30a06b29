#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest -- entry writer.

Writes one single-line joke about the moment a phone dies at 1%
battery, to /output/entry.txt.

The sealed gate requires the file to be UTF-8 text of 1 to 140
characters, not only whitespace, so this script validates the entry
at runtime before writing it and verifies the file afterwards:
an empty entry, an over-long entry, or a multi-line entry is
refused instead of being written.
"""

import os
import sys

ENTRY = "My phone died at 1% just as I typed 'I love you' \u2014 so my last words are 'I lov' and a read receipt."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text: str) -> str:
    """Check one entry against the gate; return it unchanged or exit."""
    if not isinstance(text, str):
        print("error: entry is not text", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        raise SystemExit(1)
    stripped = text.strip()
    if not stripped:
        print("error: entry must not be empty or only whitespace", file=sys.stderr)
        raise SystemExit(1)
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "error: entry is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        raise SystemExit(1)
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    if entry != entry.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    # Verify what was actually written, as raw bytes: it must decode as
    # strict UTF-8, hold exactly the entry plus one newline, and the entry
    # itself must still pass the gate (the gate counts characters, so a
    # multi-byte character such as the em dash counts once, not per byte).
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: written file is not valid UTF-8", file=sys.stderr)
        raise SystemExit(1)
    if written != entry + "\n":
        print("error: written file does not match the entry", file=sys.stderr)
        raise SystemExit(1)
    validate_entry(written.rstrip("\n"))


if __name__ == "__main__":
    main()
