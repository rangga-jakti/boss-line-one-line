# Snooze Button With a Salary

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rangga-jakti/boss-line-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rangga-jakti/boss-line-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

One line to your boss you would never send, written by a small Python program to `/output/entry.txt`. The scene is specific on purpose: a Friday evening ping disguised as a quick question, then a Monday follow-up as if the weekend never happened.

> You pinged 'quick question?' at 6:03 p.m. Friday, resurfaced Monday asking why it wasn't done: I'm your employee, not a snooze button with a salary.

The line is 148 characters, inside the 200 character gate. `validate()` checks the length, the single line rule, the specific details (the 6:03 p.m. Friday ping, the quoted question, the Monday follow-up), and the exact opening and closing words before anything is written.

## Run

```bash
python3 main.py
```

That writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/boss-out python3 main.py
```
