#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

Bounty: u-luna-dev-one-percent-one-last-line-5ede3de4
Task: one single dramatic, funny final line from a smartphone
at 1% battery, under 160 characters, one line, UTF-8.
"""

import os
from pathlib import Path

# 75 characters: dying-phone voice, one concrete scene, punch at the end.
ENTRY = "I die as I lived: at 1% in a rideshare, holding your boarding pass hostage."


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, f"entry must be 1-159 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
