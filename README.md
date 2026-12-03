[![competition](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/vickyair1/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/vickyair1/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

# One-Line Office Joke Laugh-Off

An entry for [make.fun's "One-Line Office Joke Laugh-Off" bounty](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1): one original joke about office life in a single line of at most 200 characters, judged pairwise on which line is funnier. The top ranked line takes the reward.

## The line

> My train was delayed by 'operational reasons', so now my deadline is too.

73 characters. Two named centres in one breath — the commute and the deadline. The railway's favourite non-explanation is borrowed whole and handed to the deadline, so the laugh is the quiet transfer: the narrator has learned the announcement's trick and now runs their own lateness the same way. No printer, no Monday, no meeting about a meeting — just the euphemism every commuter has heard, doing office work.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–200 characters, UTF-8, not only white space, a single clean line with no edge padding, opening on the train delay and closing on the deadline twist.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
