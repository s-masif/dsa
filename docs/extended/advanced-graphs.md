# 33.1 Advanced graphs

*Extended · about 60 minutes · builds on [21.2](../graphs/bfs-dfs.md), [22.1](../graphs/topological-sort.md)*

**You already know** DFS, BFS, topological order and Union-Find.

**After this lesson you'll be able to** find strongly connected components, bridges, an Eulerian path, and a maximum
bipartite matching, and recognise problems that need them.

## Strongly connected components (Kosaraju)

In a directed graph, an **SCC** is a largest group where every node reaches every other. Collapsing each SCC into one
node leaves a graph with no cycles. Kosaraju's algorithm: DFS to get nodes in order of finishing; then, in **reverse
finishing order**, search the **reversed** graph. Each search collects exactly one SCC.

```python
--8<-- "dsa/u30_extended.py:scc"
```

**O(V + E).** Uses: "which nodes are mutually reachable", reducing a cyclic dependency graph before topological order.
Tarjan's algorithm finds the same components in a single DFS using low-link values, like the bridge finder below.

## Bridges (critical connections)

A **bridge** is an edge whose removal disconnects the graph. During DFS, record each node's discovery time and `low`:
the earliest discovery time reachable from its subtree using at most one non-tree edge. Edge u–v (v a child) is a bridge
exactly when `low[v] > disc[u]`: nothing below v can reach u or above without that edge.

```python
--8<-- "dsa/u30_extended.py:bridges"
```

This version is recursive for clarity; for very large graphs, convert it to an explicit stack (lesson 14.1).
Articulation points (critical nodes) use the same values with `low[v] >= disc[u]`.

## Eulerian path (Hierholzer)

A path that uses **every edge exactly once**. Walk from the start, always taking an unused edge, until stuck; the
stuck node is final at that position. Backtrack and continue. Recording nodes as they become stuck and reversing gives
the path. Taking neighbours in sorted order gives the lexicographically smallest one.

```python
--8<-- "dsa/u30_extended.py:euler"
```

A directed Eulerian path exists only if at most one node has out-degree − in-degree = 1 (the start), at most one has
−1 (the end), all others are balanced, and the edges are connected.

## Maximum bipartite matching (Kuhn)

Two groups (workers and jobs); edges say who can do what; each person and each job used at most once. For each left
node, look for an **augmenting path**: a free right node, or one whose current partner can be moved to another free
right node, recursively.

```python
--8<-- "dsa/u30_extended.py:matching"
```

**O(V · E).** Larger instances use network flow (Reference notes).

All four are checked against brute force (reachability sets, removing each edge, enumerating matchings) on random
graphs, and the Eulerian path against LeetCode's published examples for Reconstruct Itinerary.

## Practice

--8<-- "practice-33.1.md"

<div class="done-box" data-lesson="33.1"></div>
