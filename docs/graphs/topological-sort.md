# 22.1 Topological sort and cycle detection

*Core · about 40 minutes · builds on [21.2](bfs-dfs.md)*

**You already know** BFS and DFS with visited sets.

**After this lesson you'll be able to** order tasks so every prerequisite comes first, detect when that's impossible
(a cycle), and do both with either Kahn's algorithm or DFS colouring.

## The problem

Courses have prerequisites: to take course 1 you must first take course 0. In what order can you take all courses, or
is it impossible? Draw a directed edge u → v for "u before v". A valid order is a **topological order**. It exists
exactly when the graph has **no directed cycle** (a cycle would require a course to come before itself).

## Kahn's algorithm: take whatever has no remaining prerequisites

The **in-degree** of a node is the number of edges pointing into it: its number of unmet prerequisites. Nodes with
in-degree 0 can go first. Taking one "meets" a prerequisite of every node it points to; a node whose count drops to 0
becomes ready.

```python
--8<-- "dsa/u21_graphs.py:kahn"
```

If a cycle exists, the nodes on it never reach in-degree 0, so fewer than n nodes are output. That one check detects
the cycle. **Cost: O(V + E).**

## DFS colouring: is there an edge back into the current path?

DFS marks each node with one of three colours:

- **white:** not visited yet;
- **grey:** on the current DFS path (started, not finished);
- **black:** finished, everything below it explored.

Reaching a **grey** node means following an edge back to a node on the current path: a cycle. Reaching a black node is
fine; it was explored on another branch.

```python
--8<-- "dsa/u21_graphs.py:dfs-cycle"
```

This version uses an explicit stack of (node, iterator over neighbours), which is how recursion works internally, so
deep graphs don't hit the recursion limit. Listing nodes in the order they turn black and reversing that list also
gives a topological order.

Both methods are tested on 500 random directed graphs (including self-loops) against a brute-force reachability check,
and every order produced is checked edge by edge.

**Undirected graphs** need a different cycle test: an edge to an already-visited node other than the one you came from,
or a Union-Find check (lesson 23.1). Two colours suffice there.

## Common mistakes

- Using a plain visited set for directed cycles: a node visited on an earlier branch isn't a cycle.
- Forgetting nodes with no edges: they still belong in the order.
- Reversing edge direction: "a requires b" is the edge b → a.

## Practice

--8<-- "practice-22.1.md"

## Quick check

??? question "Edges 0 → 1, 1 → 2, 0 → 2. Give all topological orders."
    Only one: 0, 1, 2.

??? question "Why is a black node not a cycle signal in a directed graph?"
    A black node has been fully explored and isn't on the current path, so reaching it again means two paths lead
    to it, not that the current path loops back on itself.

<div class="done-box" data-lesson="22.1"></div>
