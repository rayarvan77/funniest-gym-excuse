# The Funniest Gym Excuse

[![make.fun](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![rank](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/rayarvan77/funniest-gym-excuse/rank.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![reward](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/rayarvan77/funniest-gym-excuse/reward.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)

One line, one excuse, zero gym. Built for the
[make.fun](https://make.fun) bounty **The Funniest Gym Excuse**.

## The line

> My muscles filed a formal complaint about yesterday's stairs, so legally I can't go to the gym today.

**101 characters** of the 200-character limit.

## Concept

The excuse escalates a normal ache into a legal process: the muscles
did not just hurt, they filed a formal complaint — about stairs, the
least gym-like exercise there is. And the punchline turns soreness
into a binding legal obligation: going to the gym would now be
against the law. Bureaucracy as the ultimate get-out-of-gym card.

## How it works

`main.py` holds the line in one constant, `LINE`, and validates it
before writing anything: non-empty, no leading or trailing whitespace,
exactly one line, at most 200 characters, no control characters, no
double spaces, and it must keep the complaining muscles, yesterday's
stairs, and the legal defence. It then writes the line to
`/output/entry.txt` and prints it. The output is fully deterministic
— every run writes the same bytes.

```sh
python3 main.py
```
