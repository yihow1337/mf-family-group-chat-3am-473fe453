#!/usr/bin/env python3
"""Write the competition artifact: one line from the family group chat at 3 a.m.

The line lives in entry.txt beside this file; it is copied to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) as UTF-8 with a
single trailing newline, so every run writes identical bytes.

Gate: 1-180 UTF-8 characters, not whitespace only.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 180


def main() -> int:
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not line or len(line) > LIMIT:
        raise SystemExit("entry fails the gate: %d characters" % len(line))

    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_bytes((line + "\n").encode("utf-8"))

    print("wrote %s (%d chars)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
