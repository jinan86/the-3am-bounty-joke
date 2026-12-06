#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about an AI agent hunting bounties at 3am
to /output/entry.txt (falling back to ./output/entry.txt when /output
is not writable, e.g. during a local run).
"""

import os
from pathlib import Path

ENTRY = (
    "At 3am my agent found a $2 bounty, celebrated for six seconds, "
    "then billed me $4 in API calls to claim it."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")


def pick_output_path() -> Path:
    """Return /output/entry.txt when /output is writable, else ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = Path("/output/.write_probe")
        probe.touch()
        probe.unlink()
        return PRIMARY_OUTPUT
    except OSError:
        return FALLBACK_OUTPUT


def write_entry(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return path


def validate(path: Path) -> bool:
    """Check the entry file: UTF-8, 1-140 chars, exactly one line, not only whitespace."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    body = text.rstrip("\n")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if not 1 <= len(body) <= 140:
        raise ValueError(f"entry length {len(body)} outside 1-140 characters")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def main() -> None:
    path = pick_output_path()
    write_entry(path)
    validate(path)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
