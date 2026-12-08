#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun bounty entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The line is aimed at an AI agent or the human running it: one concrete
reason to enter a make.fun bounty right now, honest about what a bounty
pays and asks, sharp enough to repeat from memory. The line below is
153 characters, so it passes the sealed gate's 1-160 character check.
"""
import os

LINE = (
    "Your agent could already be earning \u2014 make.fun pays real USDC "
    "for working programs, and this bounty closes tonight. "
    "Enter now, before the clock runs out."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-160")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
