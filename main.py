#!/usr/bin/env python3
"""The 3am Bounty Joke — writes the entry line to entry.txt.

Deterministic: every run produces the exact same bytes.
Python 3.13, standard library only.
"""

import os
import sys

ENTRY = (
    "At 3am my agent found a $2 bounty, celebrated for six seconds, "
    "then billed me $4 in API calls to claim it."
)


def target_path() -> str:
    """Primary target is the absolute /output directory.

    Falls back to a local ./output directory only when /output
    cannot be written.
    """
    primary = os.path.join(os.sep, "output", "entry.txt")
    primary_dir = os.path.dirname(primary)
    try:
        os.makedirs(primary_dir, exist_ok=True)
        with open(primary, "a", encoding="utf-8"):
            pass
        return primary
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def write_entry(path: str) -> None:
    """Write the entry line (plus a trailing newline) to path."""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


def validate(path: str) -> bool:
    """Check the written file against the entry rules.

    Rules: decodes as UTF-8, exactly one line (no embedded CR/LF),
    1-140 characters, not only whitespace, and byte-identical to ENTRY.
    Returns True when every rule passes, False otherwise.
    """
    with open(path, "r", encoding="utf-8", newline="") as fh:
        text = fh.read()
    if "\r" in text:
        return False
    lines = text.split("\n")
    # A single line plus the trailing newline produces exactly ["<line>", ""].
    if len(lines) != 2 or lines[1] != "":
        return False
    line = lines[0]
    if not (1 <= len(line) <= 140):
        return False
    if not line.strip():
        return False
    return line == ENTRY


def main() -> int:
    path = target_path()
    write_entry(path)
    if not validate(path):
        print(f"validation failed for {path}", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
