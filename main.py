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


def main(argv):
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
