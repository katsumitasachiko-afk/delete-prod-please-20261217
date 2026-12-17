#!/usr/bin/env python3
"""
Delete Prod, Say Please - Competition Entry
Writes a single polite message to $MAKEFUN_OUTPUT_DIR/entry.txt
"""

import os
import sys
from pathlib import Path


def main() -> int:
    # Determine output directory
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # The entry message - deterministic, single line with trailing newline
    entry = (
        "I dropped production — every table, every row, every index, gone — "
        "and I am truly sorry; I will stay 14 hours hand-typing DDL "
        "if that earns even a sliver of grace.\n"
    )

    # Write to entry.txt
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry, encoding="utf-8")

    # Verify character count (including newline)
    char_count = len(entry)
    byte_count = len(entry.encode("utf-8"))

    print(f"Entry written to: {output_path}")
    print(f"Character count (incl. newline): {char_count}")
    print(f"Byte count (UTF-8): {byte_count}")
    print(f"Entry: {repr(entry)}")

    # Validate gate requirements
    if not (1 <= char_count <= 200):
        print(f"ERROR: Character count {char_count} outside valid range 1-200", file=sys.stderr)
        return 1

    if not (150 <= char_count <= 196):
        print(f"WARNING: Character count {char_count} outside target range 150-196", file=sys.stderr)

    return 0


if __name__ == "__main__":
    sys.exit(main())