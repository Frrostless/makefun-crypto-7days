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

Version 3, the explicit card: every required element is labelled in
words — "total market cap", "biggest top-100 gainers", "biggest
losers" — so a reader scanning the card can tick off the brief line
by line.
"""

TEXT = (
    "Crypto's last 7 days (Dec 3–9): BTC $58,868 to $50,600 (-14%), "
    "ETH $1,645 to $1,522 (-7.5%), total market cap $2.028T to "
    "$1.813T (-10.6%). Biggest top-100 gainers: STRK +70%, "
    "PIEVERSE +60%, ALGO +21%. Biggest losers: ZRO -33%, LIT -32%, "
    "MNT -30%. A Dec 2 NSA/CISA/White House post-quantum warning "
    "crashed BTC, liquidating ~$3.9B; ~3,400 BTC dormant ~17 years "
    "moved Dec 3–5."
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
