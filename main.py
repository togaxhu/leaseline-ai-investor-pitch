"""LeaseLine pitch entry.

Writes the recorded investor exchange to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). The text is
kept as a list of lines so the six-line structure stays easy to audit,
and a length guard enforces the 1000-character entry limit before
anything is written.
"""

import os
from pathlib import Path

LINES = [
    "LeaseLine. I check Washington shellfish-closure bulletins hourly and text oyster growers within minutes when their lease closes or reopens, with a dated harvest log.",
    "Who pays: Washington oyster growers with 1-5 leases: harvesting a closed area risks seizure; missing a reopening wastes scarce low-tide days.",
    "Price: $24 per lease per month",
    "The Investor, 63 out of 100 so far: Which growers in your first 1-5 lease group already get closure texts from the state or a co-op, and why would they switch?",
    "I answered: Honestly, I don't know yet \u2014 that is my first call list. The state posts bulletins and broad notices, but nothing maps a notice to a grower's own lease or keeps their dated harvest log, so they still check the page before each low tide. I win the ones tired of checking: a lease-specific text within minutes, log included, cancel any month.",
    "The Investor, 82 out of 100: A dated log that an inspector can read is worth more to a grower than the text that started it.",
]


def main():
    # Sanity-check the exchange shape: six non-empty lines, one per turn.
    if len(LINES) != 6 or any(not line.strip() for line in LINES):
        raise ValueError("entry must be exactly six non-empty lines")
    text = "\n".join(LINES) + "\n"
    if len(text) > 1000:
        raise ValueError(f"entry too long: {len(text)} characters (limit 1000)")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
