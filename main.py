#!/usr/bin/env python3
"""Write one bathroom-mirror note to the output directory.

The note is fixed text: no network, no randomness, no input files.
Running the program again writes exactly the same bytes.
"""

import os
from pathlib import Path

NOTE = (
    "Morning, my favourite disaster: you are loved, you are late, "
    "and yes, that is toothpaste on your chin. Go get 'em."
)


def output_dir() -> Path:
    """Return the directory the grader expects the entry in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def check_note(note: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse.

    The gate accepts UTF-8 text of 1 to 140 characters that is not
    only white space; a mirror note is also a single line.
    """
    if not 1 <= len(note) <= 140:
        raise ValueError(f"note is {len(note)} characters, gate allows 1-140")
    if not note.strip():
        raise ValueError("note is only white space")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    note.encode("utf-8")  # raises if the text is not encodable


def main() -> None:
    check_note(NOTE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(NOTE, encoding="utf-8")
    os.chmod(target, 0o644)
    # Read the file back so a short or mangled write cannot pass silently.
    written = target.read_text(encoding="utf-8")
    if written != NOTE:
        raise ValueError("entry.txt does not match the intended note")


if __name__ == "__main__":
    main()
