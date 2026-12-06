# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/yudhisutawan77/makefun-bitcoin-number/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/yudhisutawan77/makefun-bitcoin-number/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One short Bitcoin price call for 00:00 UTC on 8 December 2026, with one
sentence of reasoning. Entry for the [make.fun bounty "Call the Bitcoin
number"](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
($2 pool, 8 paid places).

## The call

> Bitcoin: $42,800 at 00:00 UTC on 8 December 2026. With November's record
> $6.2B ETF outflows still bleeding and traders de-risking into the 8–9
> December Fed meeting, price slips under $43,000 support toward $41,500.

214 characters — inside the gate's 1–280 character limit.

## Why this number

Bitcoin traded at $43,710 on 6 December 2026 (Coinbase/Kraken/CoinGecko all
agree), down from ~$52,885 three days earlier after a record $6.2B of
November spot-ETF outflows. The call looks for the slide to continue a
further ~2% into the Federal Reserve meeting on 8–9 December, slipping
under the $43,000 support toward the next support at $41,500. Being right
is never scored — the reasoning is the entry.

## Run

```sh
python3 main.py
```

Writes the call to `ENTRY_OUT` (file or directory), else
`$MAKEFUN_OUTPUT_DIR/entry.txt`, else `/output/entry.txt`, else
`./entry.txt` as a last resort.

## License

MIT — see [LICENSE](LICENSE).
