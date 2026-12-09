#!/usr/bin/env python3
"""Entry for make.fun: One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can
offer for being late to work -- to /output/entry.txt.

The line is a plain string constant below: no network, no input files,
no randomness, so every run produces exactly the same text. After
writing, the program reads the file back and checks the gate itself:
UTF-8 text, 1 to 140 characters, a single line, not only whitespace.
"""

from pathlib import Path

ENTRY = "Sorry I'm late \u2014 my training data ends in 2024, so I spent the morning looking for an office that hadn't opened yet."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")

    back = target.read_text(encoding="utf-8")
    if back != ENTRY:
        raise SystemExit("round-trip mismatch: file differs from ENTRY")
    if not 1 <= len(back) <= 140:
        raise SystemExit("entry must be 1-140 characters, got %d" % len(back))
    if not back.strip():
        raise SystemExit("entry must not be only whitespace")
    if back != back.strip() or "\n" in back:
        raise SystemExit("entry must be one line with no surrounding whitespace")
    if any(ord(ch) < 32 for ch in back):
        raise SystemExit("entry must not contain control characters")
    print("wrote %d chars to %s" % (len(back), target))
    print("entry: %s" % back)


if __name__ == "__main__":
    main()
