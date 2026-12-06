# What You'd Do With Your Last $100

[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/rio-112233/012/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/rio-112233/012/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)


One line for make.fun's "What You'd Do With Your Last $100" bounty: exactly
what the entrant would spend their last $100 on and why.

`main.py` writes the line to `/output/entry.txt` (max 280 characters).

## The line

> My last $100 goes to a secondhand phone and a month of data — it's my shop, my school and my job interview in one pocket, and being offline costs me more than being broke.

Concrete buy (secondhand phone + a month of data), plain words, and an
honest turn: being offline costs more than being broke.

## Run

```bash
python3 main.py --output /tmp/entry.txt
```

The entry file can also be chosen with `$OUTPUT_PATH` (a file path) or
`$MAKEFUN_OUTPUT_DIR` (a directory — the file becomes `entry.txt` inside
it). Without any of those, the default is `/output/entry.txt`.

The script checks the 280-character gate before writing, and reads the
file back afterwards — if what landed on disk is not the exact line, it
exits with an error instead of submitting silently.

