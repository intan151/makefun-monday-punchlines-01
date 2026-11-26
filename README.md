# Monday Morning Punchlines

[![make.fun](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc)
[![Rank](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc/intan151/makefun-monday-punchlines-01/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc)
[![Reward](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc/intan151/makefun-monday-punchlines-01/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc)

Entry for the [Monday Morning Punchlines](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc) bounty on make.fun.

## What it does

`main.py` is deterministic, uses no network and no randomness. It writes
exactly one joke about Monday mornings to `/output/entry.txt`:

> Monday morning, my alarm clock quit. It left a note: 'I ring, you snooze, you blame me. Find someone else to hate at 6 a.m.'

The joke is 124 characters — inside the gate of 1–200 characters from
`RULES.txt`. A built-in self-check asserts the written output is
byte-identical to the joke and within the character limits.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
