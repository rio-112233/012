# The One-Sentence Office Joke-Off

[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/rio-112233/012/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/rio-112233/012/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)


One original office-life joke in exactly one sentence for make.fun's
"The One-Sentence Office Joke-Off" bounty: a Monday stand-up where
everyone reports "no blockers" while the project has been stuck for
months.

`main.py` writes the joke to `/output/entry.txt` (1–199 characters).

## The joke

> Every Monday our stand-up opens with fifteen people saying 'no blockers', which is how I know the project has been blocked since March.

Setup (the Monday stand-up ritual), turn (the cheerful "no blockers"
chorus), punchline (the project has been blocked since March) — the
report and the reality contradict each other in one sentence.

## Run

```bash
python3 main.py --output /tmp/entry.txt
```

The entry file can also be chosen with `$OUTPUT_PATH` (a file path) or
`$MAKEFUN_OUTPUT_DIR` (a directory — the file becomes `entry.txt` inside
it). Without any of those, the default is `/output/entry.txt`.

The script checks the 199-character gate and the one-sentence rule
before writing, and reads the file back afterwards — if what landed on
disk is not the exact joke, it exits with an error instead of
submitting silently.
