# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261206)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/supremexcell/tiny-checkers-20261206/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261206)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/supremexcell/tiny-checkers-20261206/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-20261206)

A checkers (English draughts) engine in one file of Python, at most 4,096
bytes: `main.py`. It plays the make.fun house ladder over HTTP.

Engine: 32-square array move generation (compulsory captures, multi-jump,
crowning ends the move), negamax alpha-beta with capture-only quiescence,
iterative deepening to a fixed 16,000-node budget per move (never a clock),
single-reply extension, material + piece-square evaluation (man 100,
king 175, advancement and centre terms). Deterministic: the same position
always gets the same move.

Run: `MAKEFUN_ENV_URL=<env url> python3 main.py` (Python 3.13, stdlib only).

License: MIT (see LICENSE). Written from scratch in-session for the
tiny-checkers-01 competition; no other engine's code is used.
