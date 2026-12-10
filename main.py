"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: one exact
BTC/USD closing price for tomorrow plus the single catalyst behind it.
The call is grounded in the tape as of 10 Dec 2026: BTC reclaimed $50,000
after the Fed decision (9 Dec close ~$50,420, intraday high $51,100),
and the nearest overhead resistance is the Ichimoku cloud top at
$51,200-$51,500. The call is long with conviction: dip buyers hold
$50,000, ETF bids persist, and price clears the cloud top.
"""

import os
import sys

CALL = (
    "Bitcoin closes tomorrow at $51,850, breaking the $51,200 Ichimoku "
    "cloud top as post-Fed dip buyers defend $50,000 and spot ETF "
    "inflows keep bidding."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    sys.stdout.write(CALL)


if __name__ == "__main__":
    main()
