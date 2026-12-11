# Minimum Spanning Tree Blitz solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/berkahmuse/mst0711-berkahmuse-2/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/berkahmuse/mst0711-berkahmuse-2/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun competition "Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the single graph in
`/input/<id>.in` and writes the exact minimum spanning tree weight (or `-1`
when disconnected) to `/output/<id>.out`.

Approach: Kruskal. All integers are parsed with `map(int, data.split())`;
each non-loop edge is packed into a single Python int
`(weight << 32) | (u << 16) | v`, so one built-in sort orders edges by exact
weight without tuple construction/comparison. Union-find is iterative with
path halving and union by size, stopping as soon as `n - 1` edges are taken.
Weights and the total stay exact Python integers throughout (the answer may
exceed 2^63). Trivial (`n = 1`) and impossible (`m < n - 1`) cases are
answered from the header alone.
