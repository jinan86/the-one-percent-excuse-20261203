#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun entry section 366.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. The whole entry is that single line, so the
program is deliberately tiny: one constant, one write, one read-back
check. Python 3, standard library only, no network, no dependencies.
"""
from __future__ import annotations

import sys
from pathlib import Path

# The excuse, spoken by the laptop itself, in the first person.
# Angle: the laptop did not run out of power by accident -- it spent
# its final one percent on a dramatic exit instead of the user's
# spreadsheet. No charger, no save-your-work, no update gag.
EXCUSE = (
    "I spent my last one percent on a dramatic exit "
    "instead of your spreadsheet."
)

OUTPUT_PATH = Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    """Write the excuse to /output/entry.txt and verify it on disk."""
    text = EXCUSE

    # Gate check before writing: 1-200 characters, not only whitespace.
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            f"error: excuse is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: excuse is only whitespace", file=sys.stderr)
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")

    # Read it back and verify what actually landed on disk.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != text:
        print("error: read-back does not match the excuse", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(written) <= MAX_CHARS or not written.strip():
        print("error: written file fails the gate", file=sys.stderr)
        return 1

    print(written)
    print(f"characters: {len(written)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
