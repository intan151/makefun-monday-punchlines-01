#!/usr/bin/env python3
"""Monday Morning Punchlines — make.fun entry program.

Writes a single joke about Monday mornings (<=200 chars) to
/output/entry.txt, deterministically.
"""

import os

ENTRY = (
    "Monday morning, my alarm clock quit. It left a note: "
    "'I ring, you snooze, you blame me. "
    "Find someone else to hate at 6 a.m.'"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: what was written must be byte-identical to ENTRY.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
