# 21.2 BFS and DFS on graphs

*Core · about 45 minutes · builds on [21.1](graphs.md), [17.2](../trees/breadth-first.md)*

**You already know** breadth-first and depth-first traversal of trees.

**After this lesson you'll be able to** explore any graph without visiting a node twice, count separate groups and islands, find the
fewest steps between two places, and spread from many starting points at once.

## What changes from trees: cycles

A tree never leads back to a node you have seen. A graph can, so plain traversal would loop forever. The fix is a
**visited set** (or array): mark each node the first time you see it and never add it again.

## BFS: shortest paths in unweighted graphs

BFS discovers nodes in rings: first everything one edge away, then two edges, and so on. So **the first time BFS
reaches a node is along a path with the fewest edges.**

<div class="stepper" data-trace="graph-bfs"></div>

```python
--8<-- "dsa/u21_graphs.py:bfs"
```

Here `dist` doubles as the visited marker (−1 means unseen). Nodes 5 and 6 above are never reached: they're in a
different component.

**Time and memory:** every node enters the queue once and every edge is looked at once from each end: **O(V + E)** time, O(V)
space.

## DFS: explore everything reachable

DFS goes as deep as possible first. For "which nodes can I reach?" questions, the order doesn't matter, and an
explicit stack avoids the recursion limit:

```python
--8<-- "dsa/u21_graphs.py:components"
```

**Mark nodes when you push them**, not when you pop them, so the same node is never pushed many times.

## Grids

On a grid, neighbours are computed from coordinates. Counting islands of `"1"` cells is counting components:

```python
--8<-- "dsa/u21_graphs.py:islands"
```

## Many starting points at once: multi-source BFS

"Every minute, rot spreads from rotten oranges to adjacent fresh ones. How long until all are rotten?" All rotten
oranges spread **at the same time**, so put all of them in the queue at time 0. BFS then processes everything at
distance 1 from *any* source, then distance 2, and the last time recorded is the answer.

```python
--8<-- "dsa/u21_graphs.py:multi-source"
```

Running a separate BFS from each source would cost O(sources × (V + E)); one multi-source BFS costs O(V + E).

All functions here are checked against independent brute-force computations (repeated expansion, simulation, Floyd–
Warshall from lesson 24.3) on hundreds of random graphs and grids.

## BFS or DFS?

| Need | Use |
| --- | --- |
| Fewest edges / steps / minutes | BFS (DFS doesn't find shortest paths) |
| Reachability, components, flood fill | Either; DFS is often shorter to write |
| Cycle detection in directed graphs, topological order | DFS colours or Kahn's BFS (lesson 22.1) |
| Weighted shortest paths | Neither: Dijkstra (24.1) |

## Common mistakes

- No visited set: infinite loops on cycles.
- Marking visited when popping: nodes get queued many times (still correct for DFS reachability, but slower; for BFS
  distances it can be wrong if you then overwrite distances).
- Forgetting unreachable components: loop over every node as a possible start.
- Modifying the input grid to mark visits without saying so (or when the caller needs it later).

## Practice

--8<-- "practice-21.2.md"

## Quick check

??? question "Why does the first time BFS reaches a node give the shortest path in edges?"
    BFS removes nodes in order of distance: all nodes at distance d leave the queue before any at distance d + 1, so
    a node is discovered from a node of the smallest possible distance.

<div class="done-box" data-lesson="21.2"></div>
