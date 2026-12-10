#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single 365-character letter to /output/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

LETTER = (
    "Dear future me, the coin that 10x'd is still sitting in a wallet whose "
    "seed phrase I wrote on a grocery receipt I threw away. The trade wasn't "
    "the hard part, keeping the keys was, so from now on the phrase goes in "
    "two places before the buy button does. I still check the balance "
    "sometimes, just to look at money I can't touch. Don't learn this one "
    "twice. - Past you"
)


def validate(text):
    """Gate check: the letter must be a non-empty, <=500-char letter that
    opens with the future-self address and closes with the past-self sign-off.
    Raises ValueError on any violation so a bad build fails loudly instead
    of writing a bad entry."""
    if not text:
        raise ValueError("letter is empty")
    if len(text) > 500:
        raise ValueError(f"letter is {len(text)} characters, over the 500 limit")
    if "Dear future me" not in text:
        raise ValueError('letter must contain "Dear future me"')
    if not text.endswith("- Past you"):
        raise ValueError('letter must end with "- Past you"')
    return text


def main(argv):
    validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir and len(argv) > 1:
        out_dir = argv[1]
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
