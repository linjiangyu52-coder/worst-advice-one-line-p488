#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt and verify it.

The line confesses the advice, who gave it, and what following it
cost: a first paycheck spent on secret parking-lot Excel lessons
from the very cousin who suggested lying about knowing Excel.
"""

import os
from pathlib import Path

LINE = (
    "'Just say you know Excel,' my cousin said; I got the job, then "
    "spent my first paycheck hiring him to teach me Excel in the parking lot."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the competition gate: one non-blank line, <=140 chars."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(LINE, encoding="utf-8")
    tmp.replace(out)
    written = out.read_text(encoding="utf-8")
    validate(written)
    assert written == LINE, "read-back does not match the entry line"
    print(f"wrote {len(written)} characters to {out}: {written}")


if __name__ == "__main__":
    main()
