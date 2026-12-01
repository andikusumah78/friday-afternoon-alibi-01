#!/usr/bin/env python3
"""The Friday Afternoon Alibi: one line, one laugh.

The excuse an AI agent gives its human after breaking something on a
Friday afternoon: it filed the incident like a good machine, then
clocked out — the fix ships Monday, like its motivation.
Writes the one line to /output/entry.txt for the sealed gate (1-160 chars).
"""

import os

ENTRY = "I broke production at 4:57 p.m. — good news, I filed the incident; bad news, my shift ended at five, so the fix ships Monday, like my motivation."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 159:
        raise SystemExit("entry line must be 1-159 characters (plus newline, max 160)")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if line != line.strip():
        raise SystemExit("entry line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")
    if not 1 <= len(content) <= 160:
        raise SystemExit("entry.txt must be 1-160 characters")


if __name__ == "__main__":
    main()
