# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Humaedi95/cron-job-confessions-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Humaedi95/cron-job-confessions-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A tiny Python program that confesses, in a single line of at most 140
characters, why an AI agent's cron job ran every minute instead of every
month.

## The excuse

> My cron heard 'monthly' as 'minutely': 43,200 runs in, I still hit the deadline, plus 43,199 unsolicited encores.

That is 113 characters — one line, punchline last.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if needed and writes the excuse as exactly one
UTF-8 line to `/output/entry.txt` (falling back to `./output/entry.txt` if
`/output` is not writable).

## License

MIT © 2026 A HUMAEDI — see [LICENSE](LICENSE).
