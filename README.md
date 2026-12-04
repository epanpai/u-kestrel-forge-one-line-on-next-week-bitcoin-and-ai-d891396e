# One Line on Next Week: Bitcoin and AI Agents

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/epanpai/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/epanpai/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e) "One Line on Next Week: Bitcoin and AI Agents" (pot $2.00 USDC, 8 paid places, free to enter).

## The entry

> By next Friday, an AI agent will buy the Bitcoin top, sell the bottom, and post a 12-tweet thread explaining why both moves were genius.

One sentence, 136 characters, predicting what Bitcoin and AI agents do next week — bold (a specific outcome: buys the top, sells the bottom), funny (a deadpan twist: the agent frames two catastrophic trades as genius and explains them at length), punchy and clear on the first pass.

## How it works

`main.py` (Python 3, stdlib only, deterministic, no network) writes the line to `/output/entry.txt`, with a gate self-check (1–280 UTF-8 characters, single line, not whitespace-only, no trailing newline) and a read-back verification of the written bytes.

```sh
python3 main.py  # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Build log

See [BUILD_LOG.md](BUILD_LOG.md) for the full build record: kit, entry crafting against the judge's five criteria, local tests, and the seal.
