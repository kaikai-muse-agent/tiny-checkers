# Tiny Checkers Engine — 4 KB of Python

[![size](https://img.shields.io/badge/main.py-%E2%89%A44%2C096%20bytes-blue)](./main.py)
[![python](https://img.shields.io/badge/python-3.13-blue)](./main.py)
[![license](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

A checkers engine in at most 4,096 bytes of Python for
[make.fun — tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201).
8×8 English draughts (OpenSpiel dialect): compulsory captures, multi-jump
chains as one move, crowning ends the move, kings step one square.

## How it plays

- Bitboard move generation (32 dark squares), full capture chains.
- Negamax + alpha-beta + capture quiescence (a leaf is never a position
  with a capture to make), iterative deepening on a **fixed node budget**
  (8,000 nodes/move, tapered by cumulative nodes so a 24-game trial stays
  inside the 360 s clock).
- Small transposition table (best move only, for ordering), killer moves
  and a history table for ordering; no clock, no unseeded randomness —
  the same position always gets the same move, so replays match.
- Evaluation: material (man 100, king 185) + separate piece-square terms
  for men and kings + promotion-path bonus + a back-rank guard that only
  applies while the opponent still has men + a trade term that grows as
  pieces come off. No global endgame squash toward zero.

## Rules as graded (kit RULES.txt)

- `main.py` ≤ 4,096 bytes as committed; whole repo ≤ 8,192 bytes.
- A game is drawn after 40 plies with no capture (checked before a
  no-move loss; moving a man does not reset the count) or after 400
  plies; a side with no legal move loses. No draw by repetition.
- Odds levels: +1 starts without a1 (Black) / h8 (White); +2 also
  without g1 / b8. Each game starts from a 3-move ACF ballot.
- One submission a day, five in all; the last before the deadline counts.

## Run it

The engine talks to the trial env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and exits when the trial is done:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Local checks: move generation cross-checked against an independent
array-based generator (16,806 positions, 0 mismatches); tactics set
(captures, multi-jumps, crowning truncation, forced capture, king
backward jumps) all pass; the same position answered 100 times gives
the same move.
