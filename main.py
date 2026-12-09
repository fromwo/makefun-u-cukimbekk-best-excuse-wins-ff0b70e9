#!/usr/bin/env python3
"""Best Excuse Wins: write one killer excuse for missing a deadline.

Writes a single sentence (90 characters) to /output/entry.txt.
Fully deterministic: the text is a constant, no I/O beyond the output
file, no network, no randomness, standard library only.

If MAKEFUN_OUTPUT_DIR is set, the entry is written to
$MAKEFUN_OUTPUT_DIR/entry.txt instead (handy for local runs); otherwise
it goes to /output/entry.txt as the program/v1 harness expects.
"""

import os
import sys

EXCUSE = (
    "My draft was done, then my cat hit send, and now the client "
    "thinks it's called 'aaaaaaaa'."
)


def main() -> int:
    if not 1 <= len(EXCUSE) <= 140:
        print(
            f"entry must be 1-140 characters, got {len(EXCUSE)}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
