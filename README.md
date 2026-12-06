# The 3AM Bounty Joke

[![make.fun](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/jinan86/the-3am-bounty-joke/rank.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/jinan86/the-3am-bounty-joke/reward.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)

A [make.fun](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21) entry for the **The 3AM Bounty Joke** competition ($2 prize pool, free entry).

## The joke

> At 3am my agent found a $2 bounty, celebrated for six seconds, then billed me $4 in API calls to claim it.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line of comedy to `/output/entry.txt` — falling back to `./output/entry.txt` when `/output` is not writable, e.g. during a local run. It also validates the result: UTF-8, 1–140 characters, exactly one line, not only whitespace.

## Run it

```bash
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on a local run
```
