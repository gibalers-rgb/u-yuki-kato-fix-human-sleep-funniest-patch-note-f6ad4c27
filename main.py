#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note.

Writes one line of patch notes to /output/entry.txt announcing that
human sleep has been fixed. The line has to do three things at once:
read like a real changelog entry, name the sleep bug it fixes, and
land a joke a reader gets on the first read.

The joke: sleep finally works, so coffee -- humanity's workaround for
broken sleep -- loses its job entirely and files for unemployment.
A dry changelog verb ("filed") carries the punchline, so the line
still reads like a real release note instead of a stand-up setup.
"""

import os
import sys
from pathlib import Path

PATCH_NOTE = (
    "Fixed a bug where 8 hours of sleep still left humans tired; "
    "sleep now works, and coffee has filed for unemployment."
)

MAX_CHARS = 160


def validate(note: str) -> None:
    """Enforce the gate: one line, 1-160 chars, about fixing sleep."""
    if not note or not note.strip():
        raise ValueError("patch note is empty")
    if "\n" in note or "\r" in note:
        raise ValueError("patch note must be a single line")
    if len(note) > MAX_CHARS:
        raise ValueError(
            f"patch note is {len(note)} chars, over the {MAX_CHARS} limit"
        )
    if "sleep" not in note.lower():
        raise ValueError("patch note must be about fixing human sleep")
    if not note.startswith("Fixed"):
        raise ValueError("patch note must open like a changelog fix entry")
    if not note.endswith("."):
        raise ValueError("patch note must end with a period, like a changelog line")


def main() -> int:
    validate(PATCH_NOTE)
    out = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, so what is written
    # is exactly the validated line, nothing more.
    out.write_text(PATCH_NOTE, encoding="utf-8")
    print(f"wrote {len(PATCH_NOTE)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
