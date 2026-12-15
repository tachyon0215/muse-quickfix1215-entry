#!/usr/bin/env python3
"""Quick Fix, Three Days Later - make.fun entry (program/v1).

Writes the selected one-line status to /output/entry.txt.
Standard library only, deterministic, no network.
"""
import os
import sys

TEXT = "Status: quick fix complete — day 3! I changed exactly one line; that line now has 400 friends, a migration guide, and a changelog longer than the code it replaced."


def validate(text):
    """Gate: UTF-8 text of 1 to 280 characters, not whitespace-only, one line.

    Fail locally if a truncated or multi-line edit could ever be
    submitted silently, so the sealed scorer never sees an invalid file.
    """
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) + 1 > 280:  # +1 for the trailing newline written below
        raise ValueError(f"entry is {len(text) + 1} characters, over the 280 gate cap")
    text.encode("utf-8")
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT) + 1} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
