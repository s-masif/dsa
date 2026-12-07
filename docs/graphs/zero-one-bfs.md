# 24.2 0-1 BFS

*Extended · about 15 minutes · builds on [24.1](dijkstra.md), [10.2](../core/queues.md)*

**You already know** BFS for unweighted graphs and Dijkstra for non-negative weights.

**After this lesson you'll be able to** find shortest paths in O(V + E) when every weight is 0 or 1.

## The idea

Dijkstra needs a heap to find the closest node. With weights of only 0 and 1, the tentative distances of the nodes
waiting to be processed differ by at most 1. A **deque** keeps them in order without a heap: a node reached by a
weight-0 edge has the same distance as the current node, so it goes to the **front**; a weight-1 edge goes to the
**back**.

```python
--8<-- "dsa/u21_graphs.py:zero-one"
```

**Cost: O(V + E)**, compared with O(E log V) for Dijkstra. Checked against Floyd–Warshall on random 0/1-weighted graphs.

Typical problems: grids where moving in the arrow's direction is free and changing it costs 1, or "minimum walls to
remove" where walking on empty cells is free.

## Practice

--8<-- "practice-24.2.md"

<div class="done-box" data-lesson="24.2"></div>
