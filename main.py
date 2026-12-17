#!/usr/bin/env python3
"""Write the one reply that ends any group chat to entry.txt.

Output path resolution:
1. Optional positional argument (local runs / tests).
2. $MAKEFUN_OUTPUT_DIR/entry.txt when the env var is set.
3. /output/entry.txt (the make.fun kit default).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Closing arguments are over: thumbs-up means yes, thumbs-down means no. "
    "No reaction by six means you volunteered to do it yourself."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """Guard the kit gates: fail hard before writing if limits are broken.

    The bounty asks for one short group-chat reply, so the entry must stay
    within 25 words and 1-280 UTF-8 characters. Checking here means a bad
    future edit to ENTRY raises immediately instead of silently producing
    an entry the kit would reject.
    """
    word_count = len(text.split())
    assert word_count <= 25, f"entry has {word_count} words, limit is 25"
    char_count = len(text.encode("utf-8").decode("utf-8"))
    assert 1 <= char_count <= 280, (
        f"entry has {char_count} UTF-8 characters, must be 1-280"
    )


def main() -> None:
    validate_entry(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
