# 21.1 Graphs and their representations

*Core · about 40 minutes · builds on [5.1](../core/hash-maps.md), [17.1](../trees/binary-trees.md)*

A tree has a root, and every node except the root has exactly one parent. Drop those rules, let any node connect to any other, allow
loops, and you have a *graph*. Graphs are the most general way to describe "things and the connections between them": cities and roads,
people and friendships, web pages and links, courses and their prerequisites, the squares of a maze and the moves between them. Because
they're so general, a large share of the hardest interview problems turn out to be graph problems once you see them the right way.

This lesson is about seeing them the right way. It introduces the vocabulary, the two standard ways to store a graph in memory, and,
most usefully, the habit of spotting the graph hidden inside a problem that never uses the word. The algorithms come in the following
lessons: searching (21.2), ordering (22.1), grouping (23.1), shortest paths (24) and spanning trees (25.1).

## The vocabulary

A graph is a set of *nodes* (also called vertices) and a set of *edges*, each connecting a pair of nodes. A handful of words describe
what kind of graph you're dealing with, and each changes which algorithm fits.

In an *undirected* graph an edge goes both ways, like a two-way street or a friendship. In a *directed* graph an edge goes one way, from u
to v, written u → v, like a one-way street, a link from one web page to another, or "course A must come before course B". A *weighted*
graph gives each edge a number: a distance, a cost, a time. The *neighbours* of a node are the nodes joined to it by an edge, and its
*degree* is how many edges it has; in a directed graph, the edges coming in and going out are counted separately, as the *in-degree* and
*out-degree*.

A *path* is a sequence of nodes where each consecutive pair is joined by an edge, and a *cycle* is a path that returns to where it
started. A *connected component* of an undirected graph is a largest group of nodes that can all reach each other. A directed graph with
no cycles is called a *DAG*, a directed acyclic graph, and it's the shape of every "this must happen before that" problem. A tree, in this
language, is a connected undirected graph with no cycles, which always has exactly n − 1 edges for n nodes.

## Two ways to store a graph

The *adjacency list* stores, for each node, the list of its neighbours. It takes O(V + E) memory for V nodes and E edges. Going through a
node's neighbours is fast, which is what almost every graph algorithm does; checking whether one particular edge u–v exists costs
O(degree of u).

```python
--8<-- "dsa/u21_graphs.py:adjacency"
```

When the nodes aren't numbered 0 to n − 1, but are strings or coordinates, a `defaultdict(list)` does the same job:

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

For an undirected graph, each edge is added in both directions; for a directed graph, only from u to v. For a weighted graph, store pairs
`(neighbour, weight)` instead of just the neighbour.

The *adjacency matrix* is an n × n table where `matrix[u][v]` is 1, or the weight, when there's an edge from u to v. Checking an edge is
O(1), but the table always takes O(V²) memory, and listing a node's neighbours costs O(V) even if it has only two. It's useful for small,
dense graphs, and for algorithms that naturally work on a table, like Floyd–Warshall (lesson 24.3).

Most graphs in interviews are *sparse*: E is much smaller than V². A graph with 100,000 nodes and 200,000 edges needs about 300,000 list
entries as an adjacency list, but ten billion cells as a matrix. So the default is the adjacency list.

## Graphs hidden in problems

The real skill is noticing that a problem is a graph problem, because the statement usually doesn't say so. Ask two questions: what are
the things, and what connects them? The things become nodes, and the connections become edges.

A **grid** is the most common hidden graph. Each cell is a node, and its up, down, left and right neighbours (the offsets of lesson 4.1)
are its edges, usually only through cells that are open, like land rather than water or floor rather than wall. You almost never build this
graph explicitly; you compute a cell's neighbours on the fly as you search.

**Words** that differ in one letter, **states** of a puzzle (each arrangement of a lock, each position of a game), **accounts** that share
an email address, **people** connected by "knows" or "trusts": in each, the items are the nodes and the stated relationship is the edges. A
state graph can be enormous, so again you generate neighbours as you go instead of building it.

**Prerequisites and dependencies**, such as courses, build steps or tasks, are directed edges from each requirement to the thing it
unlocks. Asking for a valid order is asking for a topological sort (lesson 22.1); asking whether it's possible at all is asking whether the
graph has a cycle.

**Equations and comparisons**, like `a / b = 2` or "x is taller than y", become weighted or directed edges, and questions about them become
questions about paths.

## The kinds of graph questions

Once you have the graph, the question usually falls into one of a few families, and each family has its algorithm.

"Can I get from here to there?" and "which nodes belong together?" are **reachability** and **component** questions: depth-first or
breadth-first search (21.2), or Union-Find when the edges arrive over time (23.1). "What's the fewest steps?" is **shortest path without
weights**: breadth-first search (21.2), or 0-1 BFS when weights are only 0 and 1 (24.2). "What's the cheapest route?" is **shortest path with
weights**: Dijkstra (24.1), or Bellman–Ford if weights can be negative (24.3). "In what order?" is **topological sort** (22.1). "What's the
cheapest way to connect everything?" is a **minimum spanning tree** (25.1). And "which edges or nodes are critical?" is the bridges and
strongly-connected-component material of lesson 33.1.

## Worked example: three statements, three graphs

There's no LeetCode problem attached to this lesson, because building the graph is always a step inside a bigger problem. Here's the
translation step on its own, for three problems from later lessons.

*Number of Islands* (lesson 21.2) gives a grid of `"1"` (land) and `"0"` (water) and asks how many islands there are. Nodes: land cells.
Edges: between land cells that share a side. Question: the number of connected components. Algorithm: one search per unvisited land cell.

*Course Schedule* (lesson 22.1) gives a number of courses and pairs `[a, b]` meaning "to take a you must first take b". Nodes: courses.
Edges: directed, b → a. Question: can every course be taken, which means "is there a cycle?". Algorithm: topological sort.

*Network Delay Time* (lesson 24.1) gives travel times `[u, v, w]` for signals between nodes, and a starting node. Nodes: the network nodes.
Edges: directed and weighted. Question: the longest of the shortest travel times from the start. Algorithm: Dijkstra.

In each case, once the nodes, edges and question are written down, the algorithm is almost forced. That three-line translation is worth
doing explicitly, on paper or out loud, at the start of every graph problem.

## Mistakes people make

Adding an undirected edge in only one direction makes half the graph unreachable. Using an adjacency matrix for a large sparse graph runs out
of memory. Building a huge state graph up front, instead of generating neighbours as you search, wastes time and memory. And confusing the
direction of a prerequisite edge (a → b versus b → a) produces orders that are exactly backwards.

## Check yourself

??? question "A graph has 10⁵ nodes and 2 × 10⁵ edges. Which representation?"
    An adjacency list: O(V + E) is about 3 × 10⁵ entries, while a matrix would need 10¹⁰ cells.

??? question "In a grid of open and blocked cells, what are the nodes and edges?"
    The nodes are the open cells, and each open cell has an edge to each open cell directly above, below, left or right of it.

??? question "How many edges does a tree with 50 nodes have?"
    49. A connected graph with no cycles on n nodes always has n − 1 edges.

## Follow-ups interviewers ask

??? question "Adjacency list or adjacency matrix?"
    A list uses O(V + E) memory and is the default. A matrix uses O(V²) but answers 'is there an edge between u and v?' in O(1), which suits small dense
    graphs.

??? question "How do you store a grid as a graph without building it?"
    Don't build it: treat each cell as a node and compute its neighbours on the fly from the four directions, checking bounds.

??? question "The graph is given as a list of edges. What's the first thing you do?"
    Build an adjacency list with a defaultdict(list), adding both directions for an undirected graph.
<div class="done-box" data-lesson="21.1"></div>
