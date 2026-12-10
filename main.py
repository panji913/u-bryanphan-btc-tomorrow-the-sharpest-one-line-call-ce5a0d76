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

# Call components, kept separate so the thesis reads as data, not prose.
TARGET_CLOSE = "$51,850"
RESISTANCE = "$51,200 Ichimoku cloud top"
SUPPORT = "$50,000"
CATALYST = "post-Fed dip buyers defend $50,000 and spot ETF inflows keep bidding"

# The entry line, assembled from the components above. Byte-identical
# to the builder's call: changing any word here changes the entry.
CALL = (
    f"Bitcoin closes tomorrow at {TARGET_CLOSE}, breaking the {RESISTANCE} "
    f"as {CATALYST}."
)


def compose_entry() -> str:
    """Assemble the one-line call from its priced components."""
    return (
        f"Bitcoin closes tomorrow at {TARGET_CLOSE}, "
        f"breaking the {RESISTANCE} as {CATALYST}."
    )


def validate_entry(entry: str) -> str:
    """The entry must be exactly the 148-character call, no more."""
    if entry != CALL or len(entry) != 148:
        raise ValueError("entry drifted from the verified 148-character call")
    return entry


def write_entry(entry: str, out_dir: str) -> str:
    """Write the validated call to entry.txt inside out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    return path


def main() -> None:
    entry = validate_entry(compose_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(entry, out_dir)
    sys.stdout.write(entry)


if __name__ == "__main__":
    main()
