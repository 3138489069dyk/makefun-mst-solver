# makefun-mst-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/3138489069dyk/makefun-mst-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/3138489069dyk/makefun-mst-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A pure-Python minimum spanning tree solver: reads one graph from stdin and prints the exact total MST weight, or -1 when the graph is not connected. Kruskal with C-speed parsing and packed-int sorting; no third-party imports, nothing to install.

## Run it

```sh
python3 main.py < graph.txt
```

## Input / output

One graph on stdin:

```
n m
u v w        # m lines, 0-based endpoints, integer weight
```

Prints one integer: the exact total weight of the minimum spanning
tree, or `-1` when the graph is not connected. A single vertex
prints `0`.

## How it is fast

Pure Python 3, no third-party imports, no compiled code, nothing to
install — the grader runs `main.py` under python3.13.

- **Parsing in C:** `bytes.split` + `map(int, ...)` tokenise the
  whole input without a Python-level loop.
- **Sorting in C:** edges are packed into single ints
  `(weight, u, v)` bit fields whenever the vertex count and weight
  range fit in 63 bits (weights are offset by their minimum, so
  negative weights work), and `list.sort` sorts ints — about 2x
  faster than sorting tuples on dense graphs. Huge vertex counts or
  weight ranges fall back to sorting `(weight, u, v)` tuples.
- **Kruskal + union-find:** the only Python-level hot loop, with
  inlined path-halving finds (no function calls per edge) and union
  by size. It stops as soon as `n-1` edges are taken.
- **Early exits:** `n <= 1` prints `0`; fewer than `n-1` edges
  prints `-1` without sorting anything.

## Local benchmarks (this VM, Python 3.12, indicative only — the
house times on its own machine, one CPU, net of a do-nothing entry)

| case | size | time |
| --- | --- | --- |
| sparse random | n=100,000, m=500,000 | 1.19 s |
| sparse chain + extra | n=200,000, m=400,000 | 0.84 s |
| dense random | n=2,000, m=1,999,000 | 3.81 s |
| all equal weights | n=50,000, m=500,000 | 0.90 s |
| disconnected | n=100,000, m=300,000 | 0.58 s |

Correctness was checked against an independent heap-Prim
reference on 38 cases: single vertex, empty graph, negative
weights, self-loops, all-equal weights, disconnected graphs, and
30 random graphs.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nt9edf7a&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
