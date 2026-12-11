#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line (at most 200 characters): the excuse that comes right
after "it works on my machine" when the thing fails everywhere else.

The line is a fixed, deterministic string: no clock, no randomness, no
network, no model call. The output directory is /output by default and
can be overridden with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os
from pathlib import Path

# One line, 152 characters. Specific on purpose, per the judge's brief:
# the exact thing that differed (warm cache, one undocumented env var),
# the exact hour it broke (3 a.m.), and the exact person watching (the CEO).
LINE = (
    "It works on my machine \u2014 at 3 a.m. it ran on my laptop with a warm "
    "cache, the one env var I never committed, and the CEO watching the "
    "demo live on Zoom."
)


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1 to 200 characters,
    # not only white space, one line.
    line = LINE.strip()
    if not 1 <= len(line) <= 200 or "\n" in line:
        raise ValueError(f"entry line fails the gate: {len(line)} characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
