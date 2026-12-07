#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short, reasoned Bitcoin outlook ending with a Christmas Day 2026
price call to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure stdlib. Deterministic: the text is fixed at build time from market
data checked on 7 December 2026 (BTC ~$48,000, CoinGecko; Binance klines).
"""

import os

ENTRY_TEXT = """Bitcoin trades near $48,000 on 7 December, up 7% in a day but 19% below its $59,400 close of 28 November. The 3-5 December crash cut a third of its value to a $40,800 low on forced selling and macro fear, then buyers stepped in, lifting it about $7,000 off the low in two days.

Two drivers decide Christmas. First, the Fed meets 8-9 December: a hold supports risk assets, a hike revives the sell-off. Second, the halving cycle: 2025 was the bull year, so 2026's bear phase caps how far any relief rally runs before year-end.

Call: $52,000 on Christmas Day, range $45,000-$57,000, confidence 55%. Wrong if BTC closes a day below $42,000 or the Fed hikes; a close above $55,000 points to the top of the range."""


def main():
    # Gate guard: the sealed scorer only accepts 1-800 chars of UTF-8 text.
    if not 1 <= len(ENTRY_TEXT) <= 800 or not ENTRY_TEXT.strip():
        raise SystemExit("entry text fails the 1-800 char gate: %d chars" % len(ENTRY_TEXT))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print("wrote %s (%d chars)" % (path, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
