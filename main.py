#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — variant v2.

Writes a single painfully honest but polite out-of-office auto-reply
(one sentence, under 200 characters) to /output/entry.txt.

The confession: the sender deliberately left their laptop at home because
they had caught themselves answering emails at midnight just to feel
needed. A private truth, kept warm enough for a manager to let stand.
"""

import os

ENTRY = (
    "I'm away until Monday, and I'll be honest: I left my laptop at home "
    "on purpose \u2014 I was answering emails at midnight just to feel "
    "needed, so your message will get a proper reply when I'm back."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.count(".") <= 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
