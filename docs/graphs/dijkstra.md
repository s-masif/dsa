# 24.1 Dijkstra's algorithm

*Core · about 45 minutes · builds on [21.2](bfs-dfs.md), [19.1](../trees/heaps.md)*

**You already know** that BFS finds the fewest edges, and that a heap returns the smallest item in O(log n).

**After this lesson you'll be able to** find shortest paths when edges have non-negative weights, explain why Dijkstra's
greedy choice is safe, and know when it fails.

## The problem

Roads have lengths. BFS minimises the **number** of roads, not the total length: a path of two short roads can beat one
long road. We need the smallest **sum of weights**.

## The idea: settle the closest unsettled node

Keep a tentative distance for every node (infinity at first, 0 for the source). Repeatedly take the unsettled node
with the **smallest tentative distance**: that distance is final. Then **relax** its edges: if going through it gives a
neighbour a shorter distance, update the neighbour.

Why is the smallest tentative distance final? Any other route to that node would have to leave the settled region
through some other unsettled node, which is already at least as far, and with **non-negative** weights the rest of the
route can't make the total shorter.

A min-heap finds the closest unsettled node quickly.

<div class="stepper" data-trace="dijkstra"></div>

```python
--8<-- "dsa/u21_graphs.py:dijkstra"
```

Python's `heapq` can't decrease a priority in place, so we simply push a new entry and **skip outdated entries** when
they're popped (`d > dist[u]`). This "lazy deletion" is the standard Python approach.

**Time and memory:** each edge can push one entry, so the heap holds O(E) items: **O(E log E) = O(E log V)** time, O(V + E) space.
We checked it against Floyd–Warshall (lesson 24.3) on 400 random weighted graphs.

## When it fails

With a **negative** edge, a node settled early might later become reachable more cheaply, and Dijkstra wouldn't
revisit it. Use Bellman–Ford (lesson 24.3). For weights that are only 0 or 1, a simpler deque-based BFS works
(lesson 24.2).

## Variations

- **Stop early** when the target is popped, if you need only one distance.
- **Path reconstruction:** store `previous[v] = u` when relaxing, then walk back from the target.
- **Other "costs":** the path cost can be the maximum edge on the path instead of the sum (swim in rising water,
  minimum effort path); the same algorithm works as long as extending a path never makes it cheaper.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Using a plain queue (BFS) for weighted edges | Wrong distances |
| Not skipping outdated heap entries | Correct but slower; with extra work per pop, can be much slower |
| Negative weights | Wrong answers, silently |
| Marking a node settled when pushed instead of when popped | Wrong distances |

## Practice

--8<-- "practice-24.1.md"

## Quick check

??? question "In the visual, why does node 1 end at distance 3, not 4?"
    The direct edge 0 → 1 costs 4, but 0 → 2 → 1 costs 1 + 2 = 3. Node 2 is settled first (distance 1) and its edge
    relaxes node 1 to 3.

<div class="done-box" data-lesson="24.1"></div>
