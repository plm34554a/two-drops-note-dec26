#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive note for the shared coffee machine.

Writes a single family-friendly note (at most 180 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
"""

import os
from pathlib import Path

NOTE = (
    "Dear Two-Drops: thanks for leaving enough to prove the pot wasn't "
    "empty, but not enough to drink. Fresh pot's brewing — your conscience "
    "gets first cup, if it refills next time. ☕"
)

MAX_CHARS = 180


def main() -> None:
    assert len(NOTE) <= MAX_CHARS, f"note is {len(NOTE)} chars, limit {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")
    except OSError:
        # Local runs without a writable /output still show the note.
        pass
    print(NOTE)


if __name__ == "__main__":
    main()
