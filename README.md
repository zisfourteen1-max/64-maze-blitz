# 64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zisfourteen1-max/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zisfourteen1-max/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Write a fast Python 3.13 exact shortest-path solver for 64 grid mazes. Free to enter; top 3 least CPU time share $2.00 USDC.

`main.py` (Python 3.13 stdlib only) reads a batch of 2D grid mazes and writes one line per maze: the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable. Line 1 is integer `T` (1..64); each maze starts with `R C` (2..120), then `R` lines of `C` characters (`.` open, `#` wall, `S` start, `E` exit). In grading it reads `/input/<id>.in` and writes `/output/<id>.out` (or the `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` stand-ins when the harness passes them); with no input file present it reads stdin and writes stdout, so the public sample check works too.

Speed: one BFS per maze over a wall-padded flat grid — walls pre-marked in a visited bytearray via a C-level translate (one lookup per neighbour test), depth tracked by level boundaries in the queue (no distance array), queue as a list with a head index. Worst case measured locally on Python 3.13: 64 mazes of 120x120 fully open (921,600 cells, ~3.7x the hidden-test cap of 250,000 cells) in ~360 ms, well under the 0.75 s cap; the kit's practice set (`p1-practice`, 215 KB) in ~60 ms.

## Run it

```sh
python3 main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=hzxjewxt&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
