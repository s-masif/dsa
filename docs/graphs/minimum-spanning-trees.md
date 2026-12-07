# 25.1 Minimum spanning trees

*Extended · about 30 minutes · builds on [23.1](union-find.md), [24.1](dijkstra.md)*

**You already know** Union-Find and Dijkstra's heap-based search.

**After this lesson you'll be able to** connect all nodes of a weighted undirected graph with the cheapest possible set
of edges, using Kruskal's or Prim's algorithm.

## The problem

Connect n houses to a network. Each possible cable has a cost. What's the cheapest set of cables that connects
everything? The answer is a **spanning tree** (connects all nodes with n − 1 edges and no cycles) of minimum total
weight.

## Kruskal: cheapest edges first, skipping cycles

Sort the edges by weight. Take each edge unless its ends are already connected (Union-Find says so in nearly O(1)).

```python
--8<-- "dsa/u21_graphs.py:kruskal"
```

**Why it's safe (the cut property):** for any way of splitting the nodes into two groups, the cheapest edge crossing
between them belongs to some minimum spanning tree. Each edge Kruskal accepts is the cheapest edge joining two groups
that aren't yet connected. **Time and memory:** O(E log E) for sorting.

## Prim: grow one tree from a start node

Like Dijkstra, but the priority of a node is the cost of the **single edge** that attaches it to the tree, not a path
length.

```python
--8<-- "dsa/u21_graphs.py:prim"
```

**Time and memory:** O(E log E). Prim suits dense graphs given as "all pairs" (such as points on a plane), where building and
sorting every edge for Kruskal is heavier.

Both are checked against a brute force that tries every set of n − 1 edges on small random connected graphs.

## Practice

--8<-- "practice-25.1.md"

## Quick check

??? question "How many edges does a spanning tree of n nodes have, and why?"
    n − 1: each edge added without creating a cycle merges two components, and going from n components to 1 takes
    n − 1 merges.

<div class="done-box" data-lesson="25.1"></div>
