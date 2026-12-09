#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (1-199 characters) to entry.txt: the review a cat would
write about its human's life choices, in the cat's own voice.

Standard library only. Deterministic: the same line on every run.
The output directory honours MAKEFUN_OUTPUT_DIR when the harness sets
it, and defaults to /output otherwise. MAKEFUN_INPUT_DIR is accepted
(the harness may hand the entry an input directory) but this entry
needs no input data.
"""

import os
import sys

# Final line (revised from draft 1): one flowing sentence covering all
# four domains -- career and hours ("work late"), money ("the salmon
# you never share"), relationships ("date people who sneeze at me",
# "commit to") -- judged through cat priorities: salmon, the warm
# keyboard, the 3 a.m. verdict. The closing callback "it's the only
# warm thing you commit to" is the double meaning: the cat naps on
# the keyboard because it is warm, and the human commits to nothing
# warm -- the laugh lands where the sentence chooses to stop.
# Draft 1 ("Your life, reviewed: great lap, lousy hours...") was
# weaker: its only real turn ("call the empty bowl 'budgeting'")
# landed mid-list instead of closing the line.
LINE = (
    "You work late to afford the salmon you never share, "
    "date people who sneeze at me, and wonder why I sit on your "
    "keyboard: it's the only warm thing you commit to."
)


def output_dir():
    """Directory to write entry.txt into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # Accepted for harness compatibility; this entry reads no input.
    os.environ.get("MAKEFUN_INPUT_DIR")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
