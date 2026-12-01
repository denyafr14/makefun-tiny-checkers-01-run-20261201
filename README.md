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
