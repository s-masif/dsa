# 21.2 BFS and DFS on graphs

*Core · about 90 minutes · builds on [17.1](../trees/binary-trees.md), [17.2](../trees/breadth-first.md), [21.1](graphs.md)*

You already know how to walk a tree depth-first and breadth-first. Walking a graph uses exactly the same two methods, with one
addition, and that addition is what this lesson is about. In a tree you can never arrive back at a node you've already visited. In a
graph you can, because graphs can have cycles, and a walk that doesn't notice would go round a cycle forever. So graph searches keep
a record of what they've already seen.

With that one change, the two searches answer a remarkable number of questions. Which places can I reach from here? How many
separate groups are there? What's the fewest number of steps from A to B? How long until something spreads everywhere? This lesson
goes through those questions one family at a time, with more worked problems than usual, because graph search is the backbone of so
many interview problems.

## What changes from trees: a visited set

Mark each node the first time you see it, and never add a marked node to the search again. A set of nodes works for any labels; a
list of booleans works when nodes are numbered 0 to n − 1; and in a grid, you can sometimes mark a cell by changing its value. Every
node is then handled once, and every edge is looked at once from each end, so a full search costs **O(V + E)**.

## BFS: the fewest edges

Breadth-first search discovers nodes in rings around the start: first every node one edge away, then every node two edges away, and so
on. Because of that, the first time BFS reaches a node, it has reached it along a path with the fewest possible edges.

<div class="stepper" data-trace="graph-bfs"></div>

```python
--8<-- "dsa/u21_graphs.py:bfs"
```

Here the distance list doubles as the visited marker: −1 means "not seen yet". Nodes 5 and 6 in the example are never reached, because
they're in a different component. The cost is O(V + E) time and O(V) memory.

Why does it give shortest paths? The queue holds nodes in order of distance. All the nodes at distance d leave the queue before any node at
distance d + 1 does, so when a node is first discovered, it's discovered from a node at the smallest possible distance. This only works
when every edge counts the same. With weights, you need Dijkstra's algorithm (lesson 24.1).

## DFS: everything reachable

Depth-first search goes as deep as it can along one path before backing up. For questions like "which nodes can I reach?" or "how many
groups are there?", the order doesn't matter, and DFS is often the shorter code. An explicit stack avoids Python's recursion limit on large
graphs:

```python
--8<-- "dsa/u21_graphs.py:components"
```

The important habit is to mark a node as seen when you *push* it, not when you pop it. Then no node is ever pushed twice, and the stack
never holds more than V nodes.

## Grids

In a grid, the neighbours of a cell are computed from its coordinates, so you never build the graph explicitly. Counting islands of `"1"`
cells is counting connected components:

```python
--8<-- "dsa/u21_graphs.py:islands"
```

## Many starting points at once: multi-source BFS

"Every minute, rot spreads from each rotten orange to the fresh oranges next to it. How long until every orange is rotten?" All the rotten
oranges spread at the same time, so they all go into the queue at the start, at time 0. BFS then handles everything one step from *any* rotten
orange, then everything two steps away, and the last time recorded is the answer.

```python
--8<-- "dsa/u21_graphs.py:multi-source"
```

Running a separate BFS from each source would cost O(sources × (V + E)); one BFS with every source in the queue at the start costs O(V + E).
All the functions in this section are checked against independent computations, by NetworkX or by direct simulation, on hundreds of random
graphs and grids.

## The kinds of graph-search problems

**Reachability and components.** Can I get from A to B? How many separate groups? How big is the biggest? Any search works. Find if Path
Exists, Number of Islands, Flood Fill, Max Area of Island and Number of Provinces below are all this family.

**Fewest steps.** BFS, from one start, and stop when you reach the target if there is one. Word Ladder below is the classic, in a graph that
is never written down.

**Spreading from many sources.** Multi-source BFS: rotting oranges, the distance from every cell to its nearest 0 (01 Matrix below), the distance
from every room to its nearest gate.

**Searching from the edge inwards.** Sometimes it's much easier to search *backwards*, from the places that are definitely good, than to search
forwards from every cell. Pacific Atlantic Water Flow and Surrounded Regions below both start from the border.

**Copying a graph.** Clone Graph below walks the graph and builds a copy as it goes, using the visited dictionary to map each original node to
its copy.

## Spotting it in a problem

Look for **grids**, **islands**, **regions**, **connected**, **reachable**, **groups**, **spread**, and "**fewest steps**", "**minimum moves**",
"**shortest transformation**" with no weights. If the question is about the fewest steps, use BFS. If it's only about reachability or
components, use whichever you write more comfortably. If many sources spread at once, put all of them in the queue at the start. And if
searching forwards from every cell seems expensive, ask whether you can search backwards from the targets instead.

## Worked problems

### LeetCode 1971, 200 and 994 · the core searches

Find if Path Exists in Graph (1971) is BFS from the source, checking whether the destination got a distance. Number of Islands (200) is the
component count above. Rotting Oranges (994) is the multi-source BFS above. What's worth rehearsing for all three is the cost argument, O(V + E)
or O(rows × columns), and why each node is handled only once. The tests check them against NetworkX's own graph functions and against a minute-by-minute
simulation of the rot.

### LeetCode 733 · Flood Fill (Easy)

Given an image as a grid of colours, a starting pixel and a new colour, recolour the starting pixel and every pixel connected to it through
neighbours of the *same original colour*, like the paint-bucket tool in a drawing program.

This is reachability from one start, and the recolouring itself can serve as the visited marker: once a pixel has the new colour, it no longer
matches the old colour, so it won't be visited again. There's one trap. If the new colour equals the old colour, recolouring changes nothing,
so nothing gets marked, and the search would revisit pixels forever. The first `if` handles that case by returning straight away.

```python
--8<-- "dsa/worked/l21_2.py:lc733"
```

O(rows × columns) time in the worst case. The tests compare it with recolouring the connected component that NetworkX finds.

### LeetCode 695 · Max Area of Island (Medium)

Return the area, in cells, of the largest island of 1s, or 0 if there is none.

This is Number of Islands with one more number. Each search from an unvisited land cell explores exactly one island, so count the cells as
they come off the stack, and keep the largest count.

```python
--8<-- "dsa/worked/l21_2.py:lc695"
```

O(rows × columns) time and memory. The tests compare it with the largest connected component of the land cells, computed by NetworkX.

### LeetCode 547 · Number of Provinces (Medium)

There are n cities, and `isConnected[i][j]` is 1 when cities i and j are directly connected. A province is a group of cities connected directly or
indirectly. How many provinces are there?

This is counting components, but the graph arrives as an adjacency *matrix*, so a city's neighbours are the positions of the 1s in its row.
Reading a row costs O(n), so the whole search is O(n²), which is the size of the input anyway.

```python
--8<-- "dsa/worked/l21_2.py:lc547"
```

Union-Find (lesson 23.1) solves the same problem by merging cities pair by pair, and it's the better tool when connections arrive one at a time.
The tests compare this with NetworkX's component count.

### LeetCode 133 · Clone Graph (Medium)

You're given a reference to one node of a connected undirected graph, where each node has a value and a list of neighbours. Return a *deep copy*:
new nodes with the same values and the same connections, sharing nothing with the original.

Walk the graph with BFS, and use a dictionary from each original node to its copy as the visited set. When a node is seen for the first time,
create its copy and queue the original for exploring. When exploring a node, add the copy of each neighbour to the copy's neighbour list. Because
the dictionary is filled the moment a node is first seen, each original node gets exactly one copy, even though the graph has cycles.

```python
--8<-- "dsa/worked/l21_2.py:lc133"
```

O(V + E) time and O(V) memory for the dictionary. LeetCode's examples write the graph as adjacency lists of 1-based values; our test adapter builds
the original graph from that, clones it, checks that no original node appears in the copy, and reads the copy back into the same format, comparing
it with the input on random connected graphs.

### LeetCode 542 · 01 Matrix (Medium)

Given a grid of 0s and 1s, return a grid of the same size where each cell holds the distance to the nearest 0, moving up, down, left or right.

Running a BFS from each 1 to find its nearest 0 would be O((rows × columns)²). Turn it around: run *one* BFS from *all* the 0s at once. Every 0 starts
in the queue at distance 0, and BFS spreads outwards from all of them together, so the first time a cell is reached, it's reached from its nearest 0.

```python
--8<-- "dsa/worked/l21_2.py:lc542"
```

O(rows × columns) time and memory. The answer happens to equal the smallest Manhattan distance |r − r₀| + |c − c₀| to any 0, because the grid has no
walls, and that's the brute force our tests use. On a grid with walls the two would differ, while the BFS would still be right.

### LeetCode 417 · Pacific Atlantic Water Flow (Medium)

Each cell of a grid has a height. The Pacific Ocean touches the top and left edges, the Atlantic the bottom and right edges. Water flows from a cell to a
neighbour of equal or lower height. Return every cell from which water can reach *both* oceans.

The forward approach, searching downhill from every cell, repeats a huge amount of work. Search *backwards* instead. Start from all the cells along the
Pacific edges and walk *uphill* (to neighbours of equal or greater height): every cell you reach can drain into the Pacific. Do the same from the Atlantic
edges. The answer is the cells reached by both searches.

```python
--8<-- "dsa/worked/l21_2.py:lc417"
```

Two multi-source searches, each O(rows × columns). Reversing the direction of the edges, so that you search from the targets instead of to them, is a
trick worth remembering for any "which starting points can reach the goal?" question. The tests compare it with building the downhill graph in NetworkX
and checking, for every cell, which edges it can reach.

### LeetCode 130 · Surrounded Regions (Medium)

A board holds `"X"` and `"O"`. Capture every region of `"O"`s that is completely surrounded by `"X"`s, by turning it into `"X"`s. A region that touches the
border is not surrounded and stays.

Again, search from the border. Any `"O"` on the border is safe, and so is any `"O"` connected to a safe one. Mark them with a temporary `"S"` using a search
that starts from every border `"O"`. Then sweep the board once: every `"S"` becomes `"O"` again, and every remaining `"O"`, which wasn't reached, is surrounded
and becomes `"X"`.

```python
--8<-- "dsa/worked/l21_2.py:lc130"
```

O(rows × columns) time. Searching from each inner `"O"` to see whether it reaches the border would also work, but each search could cover the whole board.
The tests compare it with capturing every connected component of `"O"`s that has no border cell.

### LeetCode 127 · Word Ladder (Hard)

Given `beginWord`, `endWord` and a list of allowed words, find the length of the shortest sequence of words from `beginWord` to `endWord`, changing one letter at
a time, where every word after the first must be in the list. Return 0 if there's no such sequence. For `hit` to `cog` with the list `[hot,dot,dog,lot,log,cog]`
the answer is 5: hit, hot, dot, dog, cog.

The graph is hidden: the nodes are words, and two words are joined when they differ in exactly one letter. "Shortest sequence" with every step counting the
same means BFS. The question is how to find a word's neighbours. Comparing it with every word in the list costs O(n·L) per word. Generating every word that
differs in one letter, 26 × L candidates, and checking each in a set costs O(26·L) per word, which is much less when the list is long.

```python
--8<-- "dsa/worked/l21_2.py:lc127"
```

The answer counts words, not steps, which is why the start has length 1. If `endWord` isn't in the list, no sequence can end there, so we return 0 straight away.
The total cost is O(n · 26 · L) set lookups, each of which hashes a word of length L. A well-known speed-up searches from both ends at once and stops when the two
searches meet. The tests compare this function with NetworkX's shortest path on the explicitly built word graph.

## Mistakes people make

Forgetting the visited set loops forever on cycles. Marking nodes when popping instead of when pushing lets the same node be queued many times, which is slow and,
for BFS distances, can give wrong answers if distances are overwritten. Forgetting that the graph may have several components misses nodes; loop over every node as a
possible start. Changing the input grid to mark visits is fine when the problem allows it, but say so, and don't do it when the caller needs the grid afterwards. And in
flood-fill style problems, forgetting the "new colour equals old colour" case loops forever.

## Practice

--8<-- "practice-21.2.md"

## Check yourself

??? question "Why does the first time BFS reaches a node give the shortest path in edges?"
    BFS takes nodes out in order of distance: all nodes at distance d leave the queue before any at distance d + 1, so a node is discovered from a node at the smallest
    possible distance.

??? question "Why is one BFS from all the 0s better than one BFS per 1 in 01 Matrix?"
    One multi-source search handles every cell once, O(rows × columns). Separate searches could each cover the whole grid, which multiplies the cost by the number of
    cells.

??? question "In Pacific Atlantic, why search uphill from the oceans rather than downhill from each cell?"
    Two searches from the ocean edges find every cell that can drain to each ocean, at O(rows × columns) each. Searching from every cell repeats the same exploration for
    each one.

## Follow-ups interviewers ask

??? question "Number of Islands without changing the grid?"
    Keep a separate visited set (or a boolean grid) instead of overwriting cells. Same O(rows × cols) time, extra memory for the set.

??? question "What if the grid is too big for recursion?"
    Use BFS with a deque, or DFS with an explicit stack. Recursion depth can reach the number of cells.

??? question "Number of Islands when land is added one cell at a time, with the count after each addition?"
    Union-Find (lesson 23.1): each new land cell starts as its own island and is merged with land neighbours, adjusting the count as you go.
<div class="done-box" data-lesson="21.2"></div>
