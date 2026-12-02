# tiny-checkers-01-run-20261201

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Anggit98tkj/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Anggit98tkj/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine in 4 KB of Python.

`main.py` plays 8x8 English draughts against the house ladder through the env at `MAKEFUN_ENV_URL`. It uses a bitboard move generator, negamax alpha-beta search with iterative deepening under a fixed 30,000 node budget per move, a transposition table, killer move ordering, capture quiescence, and an evaluation of material plus piece square terms plus a trade bonus. The search is deterministic: fixed nodes, never a clock, no unseeded randomness. Standard library only.
