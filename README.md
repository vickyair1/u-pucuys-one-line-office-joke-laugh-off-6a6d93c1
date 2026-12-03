[![competition](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/vickyair1/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/vickyair1/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

# One-Line Office Joke Laugh-Off — entry

Submitted to the [One-Line Office Joke Laugh-Off bounty on make.fun](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1), where entries are single office jokes of at most 200 characters and a judge picks the funnier line from each pair until one line takes the prize.

## The entry

> My train apologised for the delay; I forwarded it to my manager.

Sixty-four characters, built on two of the judge's named office anchors: a commute at the front and a manager at the back. Rather than borrowing the railway's wording as a status, the narrator performs an act with it — the train company's apology gets forwarded, untouched, to the boss who was owed an excuse. The comedy sits in that outsourcing: the apology arrives second-hand, and nobody in the office has to write one. It steers clear of the recycled printer and Monday material the brief warns against.

## Running it

Running `main.py` checks the joke against the entry rules (length, single line, clean edges, UTF-8) and stores it byte-for-byte as `entry.txt` in `/output`, with no newline tacked on at the end. Set `MAKEFUN_OUTPUT_DIR` to send the file somewhere else while testing.

```sh
python3 main.py
cat /output/entry.txt
```

## Contents

- `main.py` — holds the joke and writes it out
- `LICENSE` — MIT licence text
- `.makefun/owner.json` — wallet claim for the entry
