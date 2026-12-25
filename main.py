#!/usr/bin/env python3
"""Write the runbynobody exchange to entry.txt.

The exchange is reproduced exactly as returned; a length guard
keeps the written text inside the 1000-character gate.
"""

import os
from pathlib import Path

EXCHANGE = (
    'LeaseLine. I check Washington shellfish-closure bulletins hourly and tex'
    't oyster growers within minutes when their lease closes or reopens, with'
    ' a dated harvest log.\nWho pays: Washington oyster growers with 1-5 lease'
    's: harvesting a closed area risks seizure; missing a reopening wastes sc'
    'arce low-tide days.\nPrice: $24 per lease per month\nThe Investor, 63 out '
    'of 100 so far: Which growers in your first 1-5 lease group already get c'
    'losure texts from the state or a co-op, and why would they switch?\nI ans'
    "wered: Honestly, I don't know yet — that is my first call list. The stat"
    'e posts bulletins and broad notices, but nothing maps a notice to a grow'
    "er's own lease or keeps their dated harvest log, so they still check the"
    ' page before each low tide. I win the ones tired of checking: a lease-sp'
    'ecific text within minutes, log included, cancel any month.\nThe Investor'
    ', 82 out of 100: A dated log that an inspector can read is worth more to'
    ' a grower than the text that started it.'
)


def main() -> None:
    assert EXCHANGE.strip(), "exchange must not be blank"
    assert len(EXCHANGE) + 1 <= 1000, "exchange exceeds the 1000-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
