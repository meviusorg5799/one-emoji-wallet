#!/usr/bin/env python3
"""Write the single-emoji wallet entry to the output directory.

Reads entry.txt beside this script, validates that it holds exactly one
emoji character, and writes that emoji plus a newline to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1

    raw = source.read_text(encoding="utf-8")
    text = raw.strip()
    if any(ch.isspace() for ch in text):
        print("error: entry must not contain whitespace or a newline", file=sys.stderr)
        return 1
    if len(text) != 1:
        print(
            f"error: entry must be exactly one emoji character, got {len(text)} characters: {text!r}",
            file=sys.stderr,
        )
        return 1
    if ord(text) <= 0x2000:
        print(
            f"error: entry is not an emoji character (U+{ord(text):04X})",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
