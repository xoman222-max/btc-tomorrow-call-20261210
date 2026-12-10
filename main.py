#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Outputs one sentence (<=160 chars): an exact BTC/USD closing price for
tomorrow (Friday 2026-12-11) and the single macro catalyst behind it.

Price basis, verified live at build time (2026-12-10 ~01:07 UTC / 09:07 Taipei):
  - CoinGecko BTC/USD $49,700 at 01:06:47Z, $49,750 at 01:08:16Z (+4.8% 24h).
  - BTC reclaimed $50,000 after the Dec 9 FOMC hike to 4.00-4.25% (25bp, as
    expected); the hawkish dot plot (median 4.6% end-2027, two more hikes)
    knocked it from $51,100 to $49,123, then it fought back above $50,000.
  - US spot BTC ETFs took in $632M across Dec 7-8 ($214M + $418.1M).
  - On-chain realized price (average cost basis) sits near $51,570: the wall
    above. $51,200 calls a decisive break through $50,000 on a soft print
    while staying just under that wall, so the level is falsifiable.
Catalyst: the US November CPI print, due today (Dec 10, 08:30 ET) -- the
scheduled data release the market has named as the next test after the Fed.
A soft print revives the case for a January pause, the one thing that
unwinds the hawkish dots; a hot print breaks the thesis outright.

Invalidation (for the submit run to re-check within 30 minutes of sending):
if the November CPI prints hot, or BTC is already trading below $50,000
with momentum down at submit time, this call is stale -- rebuild, do not
send this commit.

The grader sandbox has no network, so the call is fixed at build time and
the program is deterministic: it always writes the same bytes.
"""

import os

# The call: exact close, dated, one catalyst, no hedge.
TARGET_DATE = "Friday"          # 2026-12-11, the day after the bounty opened
TARGET_CLOSE_USD = 51200       # +~2.9% from the ~$49,750 build-time price
CATALYST = (
    "a soft November CPI print revives the January pause case "
    "and lifts it through $50,000"
)

CALL = (
    f"Bitcoin closes {TARGET_DATE} at ${TARGET_CLOSE_USD:,} "
    f"as {CATALYST}."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, gate is 1-160"
    assert CALL.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    print(CALL)
    print(f"({len(CALL)} chars, written to {path})")


if __name__ == "__main__":
    main()
