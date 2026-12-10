# 33.1 Advanced graph algorithms

*Extended · about 80 minutes · builds on [21.2](../graphs/bfs-dfs.md), [22.1](../graphs/topological-sort.md), [23.1](../graphs/union-find.md)*

The graph lessons of Part V cover what most interviews ask. This lesson covers four algorithms that come up in the harder problems, each
answering a question that plain BFS and DFS can't answer directly. Which nodes of a directed graph can all reach each other? Which edges,
if cut, would split the network? Can you travel along every edge exactly once? How many workers can be paired with jobs they're able to do?

Each algorithm is a depth-first search with something extra recorded along the way: an order of finishing, a "lowest reachable" time, a
stack of stuck nodes, or a chain of reassignments. None of them is long, but each has one idea that's worth understanding properly rather
than memorising.

## Strongly connected components (Kosaraju)

In a directed graph, a *strongly connected component* (SCC) is a largest group of nodes in which every node can reach every other. Cycles live
inside SCCs, and if you shrink each SCC to a single node, what remains has no cycles at all. That's useful: it turns a messy cyclic dependency
graph into a DAG you can topologically sort.

Kosaraju's algorithm finds the SCCs with two depth-first searches. The first records the nodes in the order their searches *finish*. The second
works on the *reversed* graph and starts new searches from nodes in *reverse* finishing order; each of those searches collects exactly one SCC. The
reason is that the node that finishes last lies in a "source" component, and in the reversed graph, a search from it can't leak out into any other
component.

```python
--8<-- "dsa/u30_extended.py:scc"
```

**O(V + E).** Tarjan's algorithm finds the same components in a single DFS using "low-link" values, the same idea as the bridge finder below.

## Bridges (critical connections)

A *bridge* is an edge of an undirected graph whose removal disconnects the graph. During a DFS, record for each node its *discovery time*, and its
`low` value: the earliest discovery time reachable from its subtree by tree edges plus at most one edge back up. An edge from u down to its child v is a
bridge exactly when `low[v] > disc[u]`: nothing in v's subtree can get back to u or above without using that edge.

```python
--8<-- "dsa/u30_extended.py:bridges"
```

O(V + E). This version is recursive for clarity; for very large graphs, convert it to an explicit stack (lesson 14.1). *Articulation points*, nodes
whose removal disconnects the graph, use the same values with `low[v] >= disc[u]`. Note that the code skips only the *edge* it came along, not the
parent node, so that two parallel edges between the same pair are handled correctly.

## Eulerian paths (Hierholzer)

An *Eulerian path* uses every edge exactly once. Hierholzer's algorithm finds one: walk from the start, always taking an unused edge, until you get stuck.
The node you got stuck at must be the *last* node of the path at that point, so record it and back up one step, then try to walk on from there. Recording
nodes as they get stuck and reversing the list gives the path. Taking neighbours in alphabetical order gives the alphabetically smallest path.

```python
--8<-- "dsa/u30_extended.py:euler"
```

O(E log E) with the sorting, O(E) without. A directed graph has an Eulerian path only if at most one node has one more edge leaving than arriving (the start),
at most one has one more arriving than leaving (the end), every other node is balanced, and all the edges are connected.

## Maximum bipartite matching (Kuhn)

There are two groups, say workers and jobs, and edges saying who can do what. Each worker can take at most one job and each job at most one worker. What's
the largest number of pairs? Kuhn's algorithm tries to place each worker in turn by searching for an *augmenting path*: a job that's free, or a job whose
current worker can be moved to a different job, recursively, freeing this one.

```python
--8<-- "dsa/u30_extended.py:matching"
```

O(V · E). Larger instances use network flow algorithms, which are mentioned in the reference notes.

All four algorithms are checked against brute force (reachability sets, removing each edge in turn, enumerating matchings) on random graphs, and against
NetworkX's own strongly-connected-components, bridges, Eulerian path and Hopcroft–Karp matching functions.

## The kinds of advanced graph problems

**Mutual reachability.** "Which nodes can all reach each other?", or shrinking cycles before a topological sort: SCCs.

**Critical edges and nodes.** "Which connections are critical?", "which servers, if they fail, split the network?": bridges and articulation points.

**Use every edge once.** Itineraries from a pile of tickets, arranging dominoes or pairs end to end, De Bruijn sequences: Eulerian paths.

**Pairing.** Assign people to tasks, students to seats, with compatibility edges: bipartite matching.

## Spotting it in a problem

"**Critical connection**", "**bridge**", "**single point of failure**": low-link values. "**Use every ticket**", "**every edge exactly once**", "**arrange the
pairs so each ends where the next begins**": Eulerian path. "**Strongly connected**", "**mutually reachable**", cycles in a directed graph that need collapsing:
SCCs. "**Maximum number of pairs**" between two groups with a compatibility relation: matching.

## Worked problems

### LeetCode 1192 · Critical Connections in a Network (Hard)

n servers are connected by undirected cables into one network. A *critical connection* is a cable whose removal leaves some servers unable to reach others. Return
all of them.

That's exactly the definition of a bridge, so the solution is the bridge finder above, called on the cables. Removing each cable and checking connectivity would be
O(E · (V + E)); low-link values do it in one DFS, O(V + E). With up to 10⁵ servers, the recursive version would hit Python's recursion limit, so for a real submission
you'd either raise the limit or convert the DFS to an explicit stack. The tests compare the answer with NetworkX's bridge finder.

### LeetCode 332 · Reconstruct Itinerary (Hard)

You get airline tickets `[from, to]`, all belonging to one traveller who started at `"JFK"`. Use every ticket exactly once and return the itinerary; if several are
possible, return the alphabetically smallest.

Every ticket is a directed edge that must be used exactly once, starting from `"JFK"`: an Eulerian path. Hierholzer's algorithm with neighbours taken in alphabetical
order gives the smallest one. Why can't a plain greedy walk, always taking the alphabetically smallest ticket, do it? Because it can wander into a dead end before
using every ticket. Hierholzer handles that naturally: the dead end is recorded as the *end* of the path, and the walk continues from earlier nodes.

```python
--8<-- "dsa/worked/l33_1.py:lc332"
```

O(E log E) for sorting the tickets. The tests check that the answer starts at `"JFK"`, uses every ticket exactly once, and equals the smallest valid itinerary found by
trying every order on small inputs.

### LeetCode 2097 · Valid Arrangement of Pairs (Hard)

You get pairs `[start, end]` of numbers. Arrange all of them in an order where each pair's end equals the next pair's start. A valid arrangement is promised to exist.

Each pair is a directed edge from its start to its end, and a valid arrangement is an Eulerian path. The only extra step is finding where it begins. If some number has
one more pair leaving it than arriving, the path must start there; if every number is balanced, the path is a cycle and can start anywhere.

```python
--8<-- "dsa/worked/l33_1.py:lc2097"
```

O(E log E) with the sorting inside `eulerian_path` (the sorting isn't needed here, since any arrangement is accepted, but it does no harm). With up to 10⁵ pairs, the iterative
form of Hierholzer used here avoids the recursion limit. The tests check that the answer uses every pair exactly once and that consecutive pairs connect.

## Mistakes people make

In Kosaraju, searching the original graph in the second pass, or using the wrong order, merges components that shouldn't be merged. In the bridge finder, skipping the parent
*node* instead of the parent *edge* gets parallel edges wrong, and using `>=` instead of `>` finds articulation points instead of bridges. In Eulerian paths, taking the greedy
smallest edge without backtracking gets stuck in dead ends, and starting from the wrong node fails when the graph isn't balanced. And recursive versions of all of these hit
Python's recursion limit on large inputs.

## Practice

--8<-- "practice-33.1.md"

## Check yourself

??? question "When is the tree edge from u to child v a bridge?"
    When `low[v] > disc[u]`: nothing in v's subtree can reach u or an earlier node without that edge.

??? question "Why does Hierholzer's algorithm record a node when it gets stuck there?"
    Getting stuck means every edge out of that node is used, so it must come last among the remaining part of the path.

??? question "Where must an Eulerian path in a directed graph start?"
    At the node with one more outgoing than incoming edge, if there is one; otherwise anywhere, since the path is then a cycle.

## Follow-ups interviewers ask

??? question "What's the difference between a bridge and an articulation point?"
    A bridge is an edge whose removal disconnects the graph; an articulation point is a node whose removal does. Both are found with the same
    discovery-time DFS, with slightly different conditions.

??? question "When does a graph have an Euler path?"
    For a connected undirected graph, when zero or two nodes have odd degree. For a directed graph, when at most one node has one more out-edge than
    in-edges, at most one has one more in-edge, and all others balance.

??? question "Why does Hierholzer's algorithm add nodes to the path when it backtracks?"
    A node is only finished when all its edges are used. Adding it on the way back builds the path in reverse, correctly splicing in any detours.
<div class="done-box" data-lesson="33.1"></div>
