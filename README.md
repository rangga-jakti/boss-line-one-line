# Narrate Every Keystroke Live

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rangga-jakti/boss-line-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rangga-jakti/boss-line-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

One line to your boss you'd never send, written by a small Python
program: three status update requests in 36 minutes on a Monday
morning, and a choice between finishing the board deck and live
narration of every keystroke.

> You asked for a status update at 10:05, 10:22, and 10:41 a.m. Monday: I can either finish the board deck or narrate every keystroke live.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of 1 to 200 characters (137 as shipped),
keeping all three timestamps and the keystroke narration.
