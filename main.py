#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line promoting Indonesia to the world, in the voice of
someone who was actually there at dawn in Yogyakarta, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the line is a constant. Python 3.13 standard library only,
no network, no randomness, no environment input beyond the output directory.
"""

import os
import sys

# Competition gate (RULES.txt): /output/entry.txt must be 1-280 characters.
MAX_CHARS = 280

LINE = (
    "At dawn in Yogyakarta, a vendor spoons jackfruit gudeg over warm rice "
    "for less than a dollar \u2014 and suddenly your flight home feels like "
    "a mistake."
)


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(LINE)} chars, outside the 1-{MAX_CHARS} gate"
        )
    if not LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read back and verify byte-for-byte: the file must hold exactly LINE.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
