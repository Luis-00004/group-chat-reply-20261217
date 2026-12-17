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


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
