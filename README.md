# sol-tomorrow-sharpest-call

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Kivye/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Kivye/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

One-sentence SOL price call for tomorrow (Dec 5) with a market thesis and
an invalidation level:

> SOL closes Dec 5 near $67.28, stalling at the 38.2% retracement of the $73.87-$63.20 flush as BTC fades back under $51,300 and caps the bounce; a close above $69.79 voids the call.

180 characters, one sentence. The level is the exact 38.2% retracement of
SOL's verified 3-day range ($73.87 high, $63.20 low, CoinGecko hourly,
fetched live when the call was built; SOL $66.88–66.95 at the time).
The driver is BTC fading back under $51,300 (−3.19% in 24h), which caps
the bounce. The invalidation is a close above $69.79, the exact 61.8%
retracement of the same range — a price any reader can check.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3, stdlib only) writes the call to `/output/entry.txt`
(`ENTRY_OUTPUT` overrides the path for local runs) and self-checks the bytes
it read back: UTF-8, 1–300 characters, exactly one line, one sentence, names
SOL, states the called price ($67.28) and the invalidation level ($69.79)
and the BTC driver. Deterministic — the same bytes on every run.

## License

MIT — see LICENSE.
