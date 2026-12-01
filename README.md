# tiny-checkers-01-run-20261201

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vedreal/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vedreal/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python, entered in the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python, 1 December 2026.

`main.py` is the whole engine: alpha-beta search with a transposition
table, quiescence through forced captures, killer/history move ordering,
and a material plus piece-square evaluation. It searches to a fixed
node budget per move, never to a clock, so every trial replays
deterministically. It talks to the env at `MAKEFUN_ENV_URL` only.

## Practice results

Local practice trials against the house ladder (kit env + scorer):

| trial | budget | W / D / L | Elo |
|------:|-------:|----------:|----:|
| 0 | 1,000 nodes/move | 6 / 10 / 8 | 994 |
| 0 | 8,000 nodes/move | 4 / 16 / 4 | 1065 |
| 0 | 20,000 nodes/move | 4 / 14 / 6 | 1115 |
| 0 | adaptive 20k/14k/9k | 5 / 14 / 5 | 1081 |
| 1 | 8,000 nodes/move, plain | 1 / 18 / 5 | 1065 |
| 3 | 8,000 nodes/move, plain | 1 / 17 / 6 | 1085 |

A/B note: a PVS + late-move-reduction + mobility variant scored lower
(mean 1040 vs 1075 over trials 1-3 at 8,000 nodes), so the submitted
engine is the plain alpha-beta version above.

## License

MIT. See [LICENSE](LICENSE).
