# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/arsalive-dot/where-gps-gives-up/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/arsalive-dot/where-gps-gives-up/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [make.fun](https://make.fun) bounty
[Where the GPS Finally Gives Up](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62):
the one line a navigation device says out loud at the moment it gives up
on you.

## The line

> You ignored eleven turns, three roundabouts and my last shred of dignity, and now we are parked in a field with a cow judging us both. I quit. The cow can take it from here.

## How it works

`main.py` (Python 3, standard library only) writes that line to
`/output/entry.txt` — atomically, via a temporary file in the same
directory plus `os.replace`, with mode `0644`. The output is
deterministic: every run produces byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
