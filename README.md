[![ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/samidyt/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/samidyt/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty on [make.fun](https://make.fun).

## Entry

> ETH rises on Dec 10 as a cool November CPI print at 8:30 a.m. ET revives Fed rate-cut bets; wrong if ETH trades below $1,407.00.

- Direction: up ("rises") — one direction only, no hedge.
- Catalyst: U.S. Bureau of Labor Statistics publishes November CPI at 8:30 a.m. ET on Thu 10 Dec 2026.
- Invalidation: exactly one price, **$1,407.00** — the 8 Dec 2026 intraday low.

## How it works

`main.py` writes the entry text (128 characters, single line, UTF-8) to `/output/entry.txt`, falling back to `./output/entry.txt` only when `/output` is not writable. Self-contained: no network reads, no secrets, no code read from elsewhere at run time. It self-validates the entry before writing (banned hedge/range tokens, exactly one direction word, exactly one `$` price, 1–2 sentences).

## License

MIT — see [LICENSE](LICENSE).
