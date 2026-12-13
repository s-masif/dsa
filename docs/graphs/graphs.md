# 21.1 Graphs and their representations

*Core · about 40 minutes · builds on [5.1](../core/hash-maps.md), [17.1](../trees/binary-trees.md)*

A tree has a root, and every node except the root has exactly one parent. Remove those rules: let any node connect to any other, and allow loops. Then you have a
*graph*.

Graphs are the most general way to describe "things, and the connections between them":

- cities and roads;
- people and friendships;
- web pages and links;
- courses and their prerequisites;
- the squares of a maze, and the moves between them.

Because graphs are so general, many of the hardest interview problems become graph problems when you see them in the correct way.

This lesson is about seeing them in the correct way. It introduces:

- the vocabulary;
- the two standard ways to store a graph in memory;
- most usefully, the habit of finding the graph hidden inside a problem that never uses the word.

The algorithms come in the following lessons: searching (21.2), ordering (22.1), grouping (23.1), shortest paths (24) and spanning trees (25.1).

## The vocabulary

A graph is a set of *nodes* (also called *vertices*) and a set of *edges*. Each edge connects a pair of nodes. A few words describe what kind of graph you have, and each one changes
which algorithm fits.

| Term | Meaning |
| --- | --- |
| *undirected* graph | an edge goes both ways, like a two-way street or a friendship |
| *directed* graph | an edge goes one way, from u to v, written u → v. Like a one-way street, a link from one web page to another, or "course A must come before course B". |
| *weighted* graph | each edge has a number: a distance, a cost, a time |
| *neighbours* of a node | the nodes joined to it by an edge |
| *degree* | how many edges a node has. In a directed graph, the edges coming in and going out are counted separately, as the *in-degree* and *out-degree*. |
| *path* | a sequence of nodes where each consecutive pair is joined by an edge |
| *cycle* | a path that returns to where it started |
| *connected component* | in an undirected graph, a largest group of nodes that can all reach each other |
| *DAG* | a directed acyclic graph: a directed graph with no cycles. It is the shape of every "this must happen before that" problem. |
| tree | in this language, a connected undirected graph with no cycles. It always has exactly n − 1 edges for n nodes. |

## Two ways to store a graph

### The adjacency list

The *adjacency list* stores, for each node, the list of its neighbours.

- It takes O(V + E) memory, for V nodes and E edges.
- Going through a node's neighbours is fast. That is what almost every graph algorithm does.
- Checking whether one particular edge u–v exists costs O(degree of u).

```python
--8<-- "dsa/u21_graphs.py:adjacency"
```

When the nodes are not numbered 0 to n − 1, but are strings or coordinates, a `defaultdict(list)` does the same job:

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

- **Undirected graph:** add each edge in both directions.
- **Directed graph:** add it only from u to v.
- **Weighted graph:** store pairs `(neighbour, weight)`, not only the neighbour.

### The adjacency matrix

The *adjacency matrix* is an n × n table, where `matrix[u][v]` is 1, or the weight, when there is an edge from u to v.

- Checking an edge is O(1).
- But the table always takes O(V²) memory.
- Listing a node's neighbours costs O(V), even if it has only two.

It is useful for small, dense graphs, and for algorithms that naturally work on a table, like Floyd–Warshall (lesson 24.3).

### Which one?

Most graphs in interviews are *sparse*: E is much smaller than V². A graph with 100,000 nodes and 200,000 edges needs about 300,000 list entries as an adjacency list, but ten billion
cells as a matrix. **So the default is the adjacency list.**

## Graphs hidden in problems

The real skill is noticing that a problem is a graph problem, because the statement usually does not say so. Ask two questions:

1. What are the things? They become nodes.
2. What connects them? The connections become edges.

**A grid** is the most common hidden graph. Each cell is a node. Its up, down, left and right neighbours (the offsets of lesson 4.1) are its edges, usually only through cells that are
open: land, not water; floor, not wall. You almost never build this graph explicitly. You calculate a cell's neighbours when you need them, as you search.

**Words** that differ in one letter, **states** of a puzzle (each arrangement of a lock, each position of a game), **accounts** that share an email address, **people** connected by
"knows" or "trusts". In each, the items are the nodes, and the stated relationship gives the edges. A state graph can be enormous, so again, you generate neighbours as you go, instead
of building it.

**Prerequisites and dependencies,** such as courses, build steps or tasks, are directed edges from each requirement to the thing that it unlocks.

- Asking for a valid order is asking for a topological sort (lesson 22.1).
- Asking whether it is possible at all is asking whether the graph has a cycle.

**Equations and comparisons,** like `a / b = 2` or "x is taller than y", become weighted or directed edges. Questions about them become questions about paths.

## The kinds of graph questions

When you have the graph, the question is usually in one of a few families, and each family has its algorithm:

| The question | Family | Algorithm |
| --- | --- | --- |
| "Can I get from here to there?", "which nodes belong together?" | **reachability** and **components** | depth-first or breadth-first search (21.2); Union-Find when the edges arrive over time (23.1) |
| "What is the smallest number of steps?" | **shortest path without weights** | breadth-first search (21.2); 0-1 BFS when weights are only 0 and 1 (24.2) |
| "What is the cheapest route?" | **shortest path with weights** | Dijkstra (24.1); Bellman–Ford if weights can be negative (24.3) |
| "In what order?" | **topological sort** | 22.1 |
| "What is the cheapest way to connect everything?" | **minimum spanning tree** | 25.1 |
| "Which edges or nodes are critical?" | bridges and strongly connected components | 33.1 |

## Worked example: three statements, three graphs

No LeetCode problem is attached to this lesson, because building the graph is always a step inside a bigger problem. Here is the translation step on its own, for three problems from
later lessons:

| | *Number of Islands* (lesson 21.2) | *Course Schedule* (lesson 22.1) | *Network Delay Time* (lesson 24.1) |
| --- | --- | --- | --- |
| Given | a grid of `"1"` (land) and `"0"` (water); how many islands are there? | a number of courses, and pairs `[a, b]` meaning "to take a, you must first take b" | travel times `[u, v, w]` for signals between nodes, and a starting node |
| Nodes | land cells | courses | the network nodes |
| Edges | between land cells that share a side | directed, b → a | directed and weighted |
| Question | the number of connected components | can every course be taken? That means "is there a cycle?" | the longest of the shortest travel times from the start |
| Algorithm | one search for each unvisited land cell | topological sort | Dijkstra |

In each case, when the nodes, edges and question are written down, the algorithm is almost forced. Do that three-line translation explicitly, on paper or aloud, at the start of every
graph problem.

## Mistakes people make

1. **Adding an undirected edge in only one direction.** Half the graph becomes unreachable.
2. **Using an adjacency matrix for a large sparse graph.** It runs out of memory.
3. **Building a huge state graph at the start,** instead of generating neighbours as you search. It wastes time and memory.
4. **Confusing the direction of a prerequisite edge** (a → b versus b → a). It produces orders that are exactly backwards.

## Check yourself

??? question "A graph has 10⁵ nodes and 2 × 10⁵ edges. Which representation?"
    An adjacency list. O(V + E) is about 3 × 10⁵ entries, while a matrix would need 10¹⁰ cells.

??? question "In a grid of open and blocked cells, what are the nodes and edges?"
    The nodes are the open cells. Each open cell has an edge to each open cell directly above, below, left or right of it.

??? question "How many edges does a tree with 50 nodes have?"
    49. A connected graph with no cycles on n nodes always has n − 1 edges.

## Follow-ups interviewers ask

??? question "Adjacency list or adjacency matrix?"
    A list uses O(V + E) memory, and it is the default. A matrix uses O(V²), but it answers 'is there an edge between u and v?' in O(1). That suits small dense graphs.

??? question "How do you store a grid as a graph without building it?"
    Do not build it. Treat each cell as a node, and calculate its neighbours when needed from the four directions, checking the boundaries.

??? question "The graph is given as a list of edges. What's the first thing you do?"
    Build an adjacency list with a defaultdict(list). Add both directions for an undirected graph.
<div class="done-box" data-lesson="21.1"></div>
