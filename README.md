# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ranggacey/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ranggacey/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers engine (8x8 English draughts) in 4,088 bytes of
Python 3.13, standard library only. Bitboard negamax with PVS, a
transposition table, killer move ordering, capture-only quiescence with
delta pruning, and a fixed 20,000-node budget per move — no clock, no
randomness, so every replay plays the same moves.

It talks to the make.fun env at `MAKEFUN_ENV_URL`: `POST /game` serves the
game in play, `POST /move` plays a move (`c3d4`, `a3c5e7`). It plays the
whole trial, up to 24 games against the house ladder, then exits.

Rules: compulsory captures, free choice among captures, multi-jumps with
the same piece, crowning ends the move, men capture forward only, kings
move one square in all four diagonals (no flying kings).

Verified locally: `perft` counts from the start position are
7 / 49 / 302 / 1469 / 7361 / 36768 at depths 1–6. In a 24-game mock trial
against a depth-3 alpha-beta house proxy it scored 20 wins, 4 draws,
0 losses, using 115 s of thinking (limit 360 s).

Entry for the make.fun bounty "The strongest checkers engine in 4 KB of
Python" ($250, closes 8 Dec 2026).

License: 0BSD — see LICENSE.
