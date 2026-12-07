#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

One line promoting Indonesia: dawn in Yogyakarta, gudeg from a street
vendor, and a flight home that suddenly feels like a mistake.

The program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and reads it back to prove the bytes match.

Standard library only. No network, no randomness, no input beyond the
output directory. Deterministic: the same line, the same bytes, every run.
"""

import os
import sys

GATE_MIN = 1
GATE_MAX = 280

LINE = (
    "At dawn in Yogyakarta, a vendor spoons jackfruit gudeg over warm rice "
    "for less than a dollar \u2014 and suddenly your flight home feels like "
    "a mistake."
)


def validate(line: str) -> None:
    """Enforce the competition gate: one line, 1-280 characters."""
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit(
            f"line is {len(line)} chars, outside the "
            f"{GATE_MIN}-{GATE_MAX} gate"
        )
    if not line.strip():
        raise SystemExit("line must not be blank")
    if line != line.strip():
        raise SystemExit("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line to entry.txt, then read it back byte-for-byte."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != line:
            raise SystemExit("entry.txt read-back mismatch")
    return path


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
