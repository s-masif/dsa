# 24.3 Bellman–Ford and Floyd–Warshall

*Extended · about 35 minutes · builds on [24.1](dijkstra.md)*

**You already know** Dijkstra's algorithm and why negative edges break it.

**After this lesson you'll be able to** find shortest paths with negative edges, limit a path to at most k edges, detect
negative cycles, and compute all-pairs distances on small graphs.

## Bellman–Ford: relax every edge, many times

A shortest path without cycles uses at most V − 1 edges. Relaxing **every** edge once can extend each best-known path by
one edge, so after V − 1 rounds every shortest path has been found.

```python
--8<-- "dsa/u21_graphs.py:bellman-ford"
```

**Cost: O(V · E).** Slower than Dijkstra, but works with negative weights.

- **At most k edges** (for example "cheapest flight with at most k stops", which is k + 1 edges): run k rounds, and
  relax from the **previous round's** distances (`prev`). Without the copy, one round could chain several edges and
  break the limit.
- **Negative cycle:** if any edge can still be relaxed after V − 1 rounds, a cycle with negative total weight is
  reachable, and "shortest path" is undefined.

The k-edge version is checked against a brute force over all walks of up to k edges.

## Floyd–Warshall: all pairs at once

For every pair (i, j), allow intermediate nodes 0, then 0 and 1, and so on. Allowing node k improves `dist[i][j]` if
going through k is shorter:

```python
--8<-- "dsa/u21_graphs.py:floyd"
```

**Cost: O(V³) time, O(V²) space.** Fine for V up to a few hundred. The loop order matters: `k` must be the outer loop.
Works with negative edges (not negative cycles; those appear as a negative `dist[i][i]`).

## Choosing a shortest-path algorithm

| Edge weights | Sources | Algorithm | Cost |
| --- | --- | --- | --- |
| All equal | one | BFS | O(V + E) |
| 0 or 1 | one | 0-1 BFS | O(V + E) |
| Non-negative | one | Dijkstra | O(E log V) |
| Any, or "at most k edges" | one | Bellman–Ford | O(V · E) |
| Any | all pairs, small V | Floyd–Warshall | O(V³) |

## Practice

--8<-- "practice-24.3.md"

<div class="done-box" data-lesson="24.3"></div>
