#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes one short ETH forecast for the next day to /output/entry.txt:
a price call, the thesis behind it, and a checkable invalidation level.
The forecast is written from market context as of 2026-12-05 (ETH ~$1,300
after a two-day liquidation cascade); the program itself needs no network.
"""

import os

ENTRY = (
    "Call: ETH bounces to $1,450 tomorrow from ~$1,300. "
    "Thesis: the Dec 4-5 flush is spent \u2014 $3.76B of leveraged positions "
    "liquidated, price swept the $1,243 low and held, spot ETH ETFs' $155M "
    "Dec 3 outflow is already priced in, and the sellers who had to sell "
    "have sold; late shorts piling in now fund the squeeze back toward "
    "the $1,414 Dec 4 close. "
    "Wrong if: ETH closes the day below $1,243 - a fresh low means forced "
    "selling is not done and the bounce thesis fails."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
