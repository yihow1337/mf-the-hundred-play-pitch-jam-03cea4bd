#!/usr/bin/env python3
"""Write the four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

ENTRY below is the pitch and the only source of truth, so every run writes
identical bytes. entry.txt beside this file is a readable copy of the same text.
"""

import os
import sys

ENTRY = """\
Name: Case Law
Hook: You're the only judge in a town that sues over everything, and every ruling you give becomes law the next plaintiff turns on you.
Core loop: A case slides onto your bench: a goat ate the mayor's hedge. Ten words from each side, then you pick one of three rulings; yours prints into the law book: "an animal is its owner's hands." Two cases later a beekeeper is sued, citing you.
Why replay: Every run deals three inherited laws and a fresh street of grudges, then builds the docket from your rulings; contradict yourself twice and the court dissolves, so you return to try the opposite sentence and watch a different town grow.
"""

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def check(text: str) -> None:
    """Hold the gate and the brief's format: four labelled lines, 120w, 800c."""
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 4, f"need four lines, got {len(lines)}"
    for line, label in zip(lines, LABELS):
        assert line.startswith(label), f"line must start with {label!r}"
    assert text.strip(), "entry is only white space"
    assert len(text) <= 800, f"{len(text)} characters, limit 800"
    assert len(text.split()) <= 120, f"{len(text.split())} words, limit 120"


def main() -> int:
    check(ENTRY)

    # Keep the repo's readable copy honest about what actually gets submitted.
    sibling = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if os.path.exists(sibling):
        with open(sibling, encoding="utf-8") as fh:
            assert fh.read() == ENTRY, "entry.txt has drifted from ENTRY"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
