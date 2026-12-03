#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the single emoji that
shows what this wallet looks like today.

Choice: the gravestone. The wallet is dead — drained by gas, bled out
by a hundred losing rounds, and buried under dust. One glyph, instantly
understood by every trader: this wallet has passed on.
"""

import os

EMOJI = "\U0001faa6"  # 🪦 headstone — the wallet is dead

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # No trailing newline: the file must be exactly one emoji and
        # nothing else — not even a line break.
        f.write(EMOJI)


if __name__ == "__main__":
    main()
