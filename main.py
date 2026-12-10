#!/usr/bin/env python3
"""Write the entry for the "Your Mom's Most Repeated Line" bounty."""

import os
from pathlib import Path

ENTRY = "喂？长沙降八度了，你那件灰外套拉链坏的别穿；腊肉到了先冻起来，别一顿全造完——钱不够就说，听见没？喂？怎么没声了？"


def validate(entry: str) -> None:
    """Reject anything that is not a single line of 1-200 characters.

    Explicit checks (not ``assert``) so validation still runs under
    ``python3 -O``.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    # Write to a sibling temp file, then atomically replace, so a crash
    # mid-write never leaves a truncated entry.txt behind.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, output_path)

    written = output_path.read_text(encoding="utf-8")
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != ENTRY:
        raise ValueError("entry.txt failed self-verification")
    validate(lines[0])


if __name__ == "__main__":
    main()
