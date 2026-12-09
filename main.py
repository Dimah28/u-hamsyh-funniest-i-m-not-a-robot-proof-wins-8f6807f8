#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one sentence (24 words) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network access; deterministic.
"""

import os
import sys

# Chosen line. Drafts rejected:
# D1 "I prove I'm human because I still type my password wrong three
# times, then blame the keyboard, the Wi-Fi, and finally myself."
# (22 words — funny, but no body in it; password-typing is a habit any
# script could claim, and the blame list is a pile of jokes.)
# D2 "My knees crack when I stand up, my phone is at 2%, and I still
# open the fridge hoping new food appeared since I last checked it."
# (26 words — over the 25-word limit, and two gags compete for the laugh.)
# D3 (chosen): one concrete body (aching back), one concrete habit
# (coffee gone cold), one concrete memory failure (forgot why the tab
# was opened) — a proof only a person with a body and a wandering
# attention span can claim, in one breath, no wasted setup.
ENTRY = (
    "I know I'm human because my back aches from sitting wrong, "
    "my coffee went cold, and I still forgot why I opened this tab."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one sentence,
    at most 25 words, 1-250 characters) instead of submitting a bad entry."""
    words = text.split()
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry is {len(text)} characters, must be 1-250")
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, must be at most 25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
