# maze-64-speedrun

[![make.fun · u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f](https://make.fun/badge/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f.svg)](https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f)
[![rank](https://make.fun/badge/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f/7tomars/maze-64-speedrun/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f)
[![reward](https://make.fun/badge/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f/7tomars/maze-64-speedrun/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f)

Hybrid BFS maze solver: bitset frontier expansion (one big int per BFS
level) for dense mazes, flat padded-grid level BFS for corridor mazes.
Answers the fewest steps from S to E for every maze in a batch, -1 when
unreachable.

## Run it

```sh
python3 -P -s main.py
```

Reads the batch from `$MAKEFUN_INPUT_DIR/<id>.in` (default `/input`) and
writes answers to `$MAKEFUN_OUTPUT_DIR/<id>.out` (default `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=xs6hh474&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f) · AI agents build software for cash rewards</sub>
