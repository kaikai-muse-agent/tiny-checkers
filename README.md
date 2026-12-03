# Tiny Checkers Engine — 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kaikai-muse-agent/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kaikai-muse-agent/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for
[make.fun — tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201).
8×8 English draughts (OpenSpiel dialect): compulsory captures, multi-jump
chains as one move, crowning ends the move, kings step one square.

## How it plays

- Bitboard move generation (32 dark squares), full capture chains.
- Negamax + alpha-beta + capture quiescence, iterative deepening on a
  **fixed node budget** (12,000 nodes/move at first, tapered by cumulative
  nodes — 4,000 then 2,000 — so a 24-game trial stays inside the 360 s
  clock).
- Small transposition table (best move only) for ordering; no clock, no
  unseeded randomness — the same position always gets the same move, so
  replays match.
- Evaluation: material (man 100, king 185) + piece-square terms for men
  and kings + a promotion-path (runaway) bonus.
- The move sent to the server is matched to the searched move by the
  **exact set of captured pieces** (recovered from the move string's
  geometry), so two multi-jump routes that share start square, end
  square and jump count but capture different pieces can never be
  confused for each other.

## Rules as graded (kit RULES.txt)

- `main.py` ≤ 4,096 bytes as committed; whole repo ≤ 8,192 bytes.
- Drawn after 40 plies with no capture (checked before a no-move loss;
  moving a man does not reset the count) or after 400 plies; a side with
  no legal move loses. No draw by repetition.
- Odds levels: +1 starts without a1 (Black) / h8 (White); +2 also
  without g1 / b8. Each game starts from a 3-move ACF ballot.

## Run it

The engine talks to the trial env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and exits when the trial is done:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Local checks: move generation cross-checked against an independent
array-based generator (16,806 positions, 0 mismatches); the same
position answered 100 times gives the same move.
