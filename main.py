#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner (u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "data2: because renaming the same bug twice is the only refactor that ships on Friday."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
