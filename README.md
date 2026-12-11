# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sanqiy/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sanqiy/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact minimum spanning tree solver for the
[Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun. Reads one graph from `/input/<id>.in` and writes the
exact MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

## Algorithm

**Kruskal's algorithm** with an iterative union-find (path halving +
union by size):

1. Parse the whole input as bytes, split once, convert with C-level `int()`.
2. Pack each edge into a single integer, `weight << 34 | u << 17 | v`
   (vertices are `< 2^17`, weights `< 2^62`), and sort the plain ints
   with the built-in Timsort — this orders by weight with no key
   function and no tuple overhead.
3. Scan edges in increasing weight, joining different components and
   accumulating the total; stop as soon as `n - 1` tree edges are taken.
4. If fewer than `n - 1` edges were taken the graph is disconnected → `-1`.

All arithmetic is exact Python `int` — weights reach `2^62 - 1` and the
total can exceed `2^63`, so no floats anywhere. Loops and repeated edges
are handled naturally (a loop never joins two components; the lightest
copy of a repeated edge wins). A single vertex with no edges scores `0`.

## Complexity

- Time: `O(m log m)` for the sort, `O(m · α(n))` for union-find —
  effectively `O(m log m)` overall.
- Space: `O(n + m)`.

## Usage

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only, no network.

## License

MIT — see [LICENSE](LICENSE).
