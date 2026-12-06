# Tiny Checkers Engine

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
