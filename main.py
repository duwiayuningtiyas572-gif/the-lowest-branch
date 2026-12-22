#!/usr/bin/env python3
"""The Lowest Branch — one complaint, one mechanism, verdict on the last word.

128 of 200 characters: the tree hid the ring box for 19 nights, Mom found
it at dawn, and the consequence lands permanently on Dad.
"""

import os
from pathlib import Path

ENTRY = (
    "You made me hide Mom's ring box in my lowest branch for 19 nights, "
    "Dad; she found it at dawn—so congratulations, you're engaged."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
