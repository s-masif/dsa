# 23.1 Union-Find

*Core · about 35 minutes · builds on [21.1](graphs.md), [2.3](../foundations/cases-and-amortized.md)*

**You already know** connected components found with BFS or DFS.

**After this lesson you'll be able to** maintain groups that only ever merge, answering "are a and b in the same group?"
almost in O(1), and use it to detect cycles and count components as edges arrive.

## The problem

Edges arrive one at a time. After each, you must say whether two nodes are connected, or whether the new edge closed a
cycle. Rerunning BFS after every edge costs O(V + E) each time.

## The idea: every group is a tree with a representative root

Each node stores a **parent**; following parents leads to the group's **root**, which represents the group.

- `find(x)`: follow parents to the root.
- `union(a, b)`: find both roots; if they differ, make one root the parent of the other.

Two nodes are connected exactly when `find` gives the same root.

<div class="stepper" data-trace="dsu"></div>

```python
--8<-- "dsa/u21_graphs.py:dsu"
```

### Two tricks that keep the trees flat

- **Union by size:** attach the smaller tree under the larger one, so a node's depth only grows when its group at
  least doubles: depth stays O(log n).
- **Path compression:** after a `find`, point every node on the path straight at the root, so later finds are short.

With both, a sequence of m operations costs O(m · α(n)), where α is the inverse Ackermann function, which is at most 4
for any input that fits in the universe. In practice: **nearly O(1) amortized per operation.**

## Uses

- **Cycle detection in an undirected graph:** an edge whose ends already share a root closes a cycle (that's what
  `union` returning False means).
- **Counting components** as edges arrive: start with n, subtract one for every successful union.
- **Kruskal's minimum spanning tree** (lesson 25.1).
- Grouping items by "shares something": accounts with a common email, equations a == b.

Union-Find can't **split** groups. If edges are removed, use another method.

The class is checked against BFS component counts on random graphs.

## Practice

--8<-- "practice-23.1.md"

## Quick check

??? question "In the visual, why does union(0, 2) do nothing?"
    0 and 2 were already joined through earlier unions (0–1, 2–3, 1–3), so they have the same root. Adding the edge
    0–2 would close a cycle.

<div class="done-box" data-lesson="23.1"></div>
