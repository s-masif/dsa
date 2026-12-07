# 21.1 Graphs and their representations

*Core · about 25 minutes · builds on [5.1](../core/hash-maps.md), [17.1](../trees/binary-trees.md)*

**You already know** trees, where each node has children and there are no loops.

**After this lesson you'll be able to** describe a graph, choose between an adjacency list and a matrix, and build either
from a list of edges.

## The idea: things and connections

A **graph** is a set of **nodes** (vertices) and **edges** connecting pairs of them. Roads between cities, friendships,
course prerequisites and pixels next to each other are all graphs. A tree is a graph with no cycles in which every node
can be reached from the root.

| Word | Meaning |
| --- | --- |
| Undirected / directed | An edge goes both ways / only from u to v (u → v) |
| Weighted | Each edge has a number: a length, cost or time |
| Neighbours | Nodes joined to u by an edge |
| Degree | Number of edges at a node (in a directed graph: in-degree and out-degree) |
| Path, cycle | A sequence of edges; a path that returns to its start |
| Connected component | A largest group of nodes that can all reach each other (undirected) |

## Two representations

**Adjacency list:** for each node, the list of its neighbours. Space O(V + E) for V nodes and E edges. Iterating over
a node's neighbours is fast; checking "is there an edge u–v?" costs O(degree).

```python
--8<-- "dsa/u21_graphs.py:adjacency"
```

```pycon
>>> from collections import defaultdict
>>> edges = [(0, 1), (1, 2), (2, 0), (2, 3)]
>>> graph = defaultdict(list)          # works for any node labels, not just 0..n-1
>>> for u, v in edges:
...     graph[u].append(v)
...     graph[v].append(u)
...
>>> graph[2]
[1, 0, 3]
```

**Adjacency matrix:** an n × n table with `matrix[u][v] = 1` (or the weight) when there's an edge. Space O(V²); edge
checks are O(1). Useful only for small, dense graphs.

Most interview graphs are **sparse** (E much smaller than V²), so use an adjacency list.

## Graphs hidden in problems

Many problems are graphs without saying so:

- A **grid**: each cell is a node and its up/down/left/right cells are neighbours (lesson 4.1's offsets). No need to
  build a graph; compute neighbours on the fly.
- **Words** that differ by one letter, **states** of a puzzle, **accounts** that share an email: nodes are the items,
  edges are the stated relationship.
- **Prerequisites**: a directed edge from each requirement to what it unlocks.

## Quick check

??? question "A graph has 10⁵ nodes and 2 × 10⁵ edges. Which representation?"
    An adjacency list: O(V + E) is about 3 × 10⁵ entries, while a matrix would need 10¹⁰ cells.

<div class="done-box" data-lesson="21.1"></div>
