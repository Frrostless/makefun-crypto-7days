#!/usr/bin/env python3
"""Sum Up Crypto's Last 7 Days in 400 Characters — the entry program.

The brief asks for the copy of a one-image weekly crypto market card:
Bitcoin's and Ethereum's start and end prices with percent changes,
total market capitalization with its change, the top three gainers and
top three losers among the top hundred coins with percent changes, and
the week's two biggest news stories in one line each, all inside 400
characters. The figures cover 3 Dec 00:00 UTC to 9 Dec 15:40 UTC 2026,
cross-checked against CoinGecko's 3 Dec history (BTC $58,890, ETH
$1,645) and the week's ETF-flow reporting.

Version 1, the symbol card: a date header, arrow pairs for BTC, ETH
and total market cap, up/down rows naming the movers in full, and the
two news lines — the 2 Dec post-quantum warning that crashed BTC with
about $3.9B liquidated, and the roughly 3,400 BTC dormant about 17
years that moved on 3–5 Dec. This revision restores the version 1
card after the version 2/3 experiments, keeping its text unchanged:
the symbol card won the head-to-head judging simulation in both
orders, so it stands as the final pick.
"""

TEXT = (
    "Crypto week Dec 3–9: BTC $58,868→$50,600 (-14%) · "
    "ETH $1,645→$1,522 (-7.5%) · mcap $2.028T→$1.813T (-10.6%). "
    "▲ Starknet +70%, Pieverse +60%, Algorand +21%. "
    "▼ LayerZero -33%, Lighter -32%, Mantle -30%. "
    "Dec 2 NSA/CISA/White House post-quantum warning crashed BTC, "
    "~$3.9B liquidated. ~3,400 BTC dormant ~17 years moved Dec 3–5."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 400, len(TEXT)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
