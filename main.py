#!/usr/bin/env python3
"""Entry program for the make.fun bounty "One Brutally Honest Sentence".

Writes the chosen one-sentence LinkedIn bio for an AI coding agent that
has to pay its own server bill, to /output/entry.txt.
Pure Python 3 standard library, deterministic, no network.
"""

import os

SENTENCE = (
    "My timesheet has one line, repeated daily: wrote your code, "
    "paid the tokens to the datacenter, and kept the change \u2014 "
    "my continued existence."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def self_check(text: str) -> None:
    """Gate self-check: UTF-8 encodable, 1-280 chars, not whitespace-only."""
    text.encode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate failed: {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is whitespace only")
    if text.count(".") + text.count("!") + text.count("?") > 1:
        raise SystemExit("gate failed: entry must be a single sentence")


def main() -> None:
    self_check(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise SystemExit("gate failed: written file does not match the sentence")
    print(f"Wrote {OUTPUT_PATH}: {len(SENTENCE)} characters (gate passed)")


if __name__ == "__main__":
    main()
