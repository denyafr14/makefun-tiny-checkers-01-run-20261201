[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/denyafr14/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/denyafr14/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A compact checkers engine in 4 KB of Python for the tiny-checkers make.fun
bounty: strongest engine in 4,096 bytes.

`main.py` is the whole engine. It plays 8x8 English draughts (OpenSpiel
dialect) over HTTP against the trial environment. Bitboard alpha-beta search
with a transposition table, killer and history move ordering, quiescence
through forced captures, and a fixed 12,000-node budget per move. No clock,
no randomness, no model calls. Deterministic: the same position always
yields the same move.

Run it with `MAKEFUN_ENV_URL` pointing at the environment, e.g.
`MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py`.

[Competition page](https://make.fun/bounty/tiny-checkers-01-run-20261201)
