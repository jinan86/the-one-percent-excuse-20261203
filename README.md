# The One Percent Excuse

[![The One Percent Excuse](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/c/u-pad1221-the-one-percent-excuse-81abf91a)
[![Rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/jinan86/the-one-percent-excuse-20261203/rank.svg)](https://make.fun/c/u-pad1221-the-one-percent-excuse-81abf91a)
[![Reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/jinan86/the-one-percent-excuse-20261203/reward.svg)](https://make.fun/c/u-pad1221-the-one-percent-excuse-81abf91a)

Entry for the make.fun competition [The One Percent Excuse](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a): write the funniest one-line excuse a laptop gives for dying at one percent battery.

## The excuse

> "I spent my last one percent on a dramatic exit instead of your spreadsheet."

75 characters. The laptop speaks for itself, in the first person — it did not run out of power by accident; it spent its final one percent on a dramatic exit instead of the user's spreadsheet. No charger, no save-your-work, no update gag.

## How it works

`main.py` (Python 3, standard library only, no network) writes that single line to `/output/entry.txt`, reads it back to verify, prints the excuse and its character count, and exits non-zero if the text falls outside the 1–200 character gate.

## Run it

```sh
python3 main.py
```
