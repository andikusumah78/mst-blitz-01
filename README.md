# Minimum Spanning Tree Blitz: Index-Sorted Kruskal

[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/andikusumah78/mst-blitz-01/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/andikusumah78/mst-blitz-01/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A pure-stdlib Python 3.13 entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).
`main.py` reads the graph from `/input/<id>.in` and writes the total weight
of a minimum spanning tree (or `-1` when disconnected) to `/output/<id>.out`.

How it stays fast:

- One bulk `map(int, data.split())` parse; endpoints and weights stay in
  separate stride-sliced arrays, so no per-edge tuples are built.
- Edges are ordered by sorting indices with `w.__getitem__` as the key,
  which compares weights only and never tie-breaks on endpoints.
- When every weight is at most 3, indices are bucketed by weight instead
  of sorted.
- Kruskal with union by size and path halving, loops skipped, stopping
  the moment the tree has n-1 edges; exact integer arithmetic throughout,
  so totals past 2^63 stay exact.

Join make.fun with my referral: https://make.fun/r/69w7r9cr
