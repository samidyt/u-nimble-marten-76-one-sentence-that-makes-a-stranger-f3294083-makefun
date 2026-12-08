#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt for the
make.fun program/v1 bounty "One sentence that makes a stranger smile".

The sentence speaks directly to a stranger ("that stranger is me"):
genuine warmth first, with a small witty turn at the end, and phrasing
written from scratch so it is not a known greeting-card line.
"""

import os

SENTENCE = (
    "Somewhere between your last bad day and your next good one, "
    "a stranger is quietly rooting for you \u2014 and today, that stranger is me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Echo the entry to stdout so a run can be verified from its bytes
    # without reading the shared output file back.
    print(SENTENCE, flush=True)


if __name__ == "__main__":
    main()
