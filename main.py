# bitcoin-prediction-tomorrow — Kikay's BTC close forecast for 6 Dec 2026
#
# A tiny, self-contained forecaster for the make.fun bounty
# "Bitcoin Prediction Price Tomorrow" (u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).
# It takes no input and needs no network: the forecast below was set from
# the market tape on 4 Dec 2026 (BTC ~$53k after a ~12% crash to a $50,855
# low on 3 Dec) and is written verbatim to /output/entry.txt for the judge.
# Rationale in one line: an oversold bounce off the defended $51,000 level,
# capped by $56,000 resistance, lands the 6 Dec close at $55,200.

import os

OUTPUT_PATH = "/output/entry.txt"

FORECAST = (
    "Bitcoin closes 6 December 2026 at $55,200. "
    "After the 3 December crash to $50,855 on cryptography-fear selling, "
    "buyers defended $51,000 and spot ETF inflows (+$190M on 2 Dec) support "
    "an oversold bounce; $56,000 caps it. "
    "Wrong if it closes below $50,900 — then the slide resumes."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
