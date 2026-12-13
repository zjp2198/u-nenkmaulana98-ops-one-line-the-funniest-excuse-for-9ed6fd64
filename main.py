#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late.

Writes one line to /output/entry.txt (or the path given as argv[1]).
Standard library only, fully deterministic: the same line every run.
"""

import os
import sys

# The excuse: no traffic, no alarm clock, no cat — a small, specific,
# impossible domestic incident delivered completely deadpan. The mirror
# is supposed to follow; this morning it led, and that raises a chain-
# of-command question nobody can leave unresolved before leaving home.
ENTRY = (
    "Sorry I'm late — my reflection blinked first this morning, so "
    "we spent an hour renegotiating who's in charge."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
