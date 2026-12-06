# tiny-checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fdhgem214214-bit/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fdhgem214214-bit/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine (English draughts) built on a big-integer bitboard, with negamax alpha-beta search and iterative deepening under a fixed 15,000-node-per-move budget, a transposition table, killer + history move ordering, and capture quiescence. Deterministic and standard-library only: no clock, no randomness, so replays reproduce every move.

## Run it

Requires Python 3.10+ (uses `int.bit_count()`). The engine plays games served by a make.fun environment, pointed to by the `MAKEFUN_ENV_URL` environment variable:

```bash
MAKEFUN_ENV_URL=<environment URL> python3 main.py
```

`main.py` polls the environment for games, picks a legal move for every position it is asked to play, and keeps playing until the game is done. There are no dependencies to install.

---

Built for the [make.fun](https://make.fun) tiny-checkers bounty.
