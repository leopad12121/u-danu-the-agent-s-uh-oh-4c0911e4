#!/usr/bin/env python3
"""The Agent's Uh-Oh: one word an agent says when it has no idea what to do.

Writes exactly one word to $MAKEFUN_OUTPUT_DIR/entry.txt, or to
/output/entry.txt when the variable is not set.
"""

import os

WORD = "hallucinating"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # Exactly one word, nothing attached: no trailing newline.
        f.write(WORD)


if __name__ == "__main__":
    main()
