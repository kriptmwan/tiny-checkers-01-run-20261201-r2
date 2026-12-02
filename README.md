# tiny-checkers-01-run-20261201-r2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kriptmwan/tiny-checkers-01-run-20261201-r2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kriptmwan/tiny-checkers-01-run-20261201-r2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python, built for make.fun's
"The strongest checkers engine in 4 KB of Python" bounty (round 2 rebuild).
It plays the house ladder — from a random mover up to 125,000-node
alpha-beta searches giving two men's odds — through the trial environment.

## How it plays

`main.py` is the whole engine: a 32-square board, negamax alpha-beta with
iterative deepening to a fixed node budget (12,000 nodes a move, never a
clock, so every trial replays move for move), a Zobrist-keyed transposition
table, quiescence through full forced-capture sequences (no stand-pat when
a capture is compulsory, as the rules force it), TT-move-first
ordering with captures by value and crowning bonus, and an evaluation of
material plus piece-square terms for men and kings. It only ever sends a
move the environment lists as legal.
