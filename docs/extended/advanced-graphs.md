# 33.1 Advanced graph algorithms

*Extended · about 80 minutes · builds on [21.2](../graphs/bfs-dfs.md), [22.1](../graphs/topological-sort.md), [23.1](../graphs/union-find.md)*

The graph lessons of Part V cover what most interviews ask. This lesson covers four algorithms that come up in the harder problems. Each answers a question that plain BFS and DFS cannot
answer directly:

- Which nodes of a directed graph can all reach each other?
- Which edges, if cut, would split the network?
- Can you travel along every edge exactly once?
- How many workers can be paired with jobs that they are able to do?

Each algorithm is a depth-first search with something extra recorded along the way:

- an order of finishing;
- a "lowest reachable" time;
- a stack of stuck nodes;
- a chain of reassignments.

None of them is long. But each has one idea that is worth understanding properly, not memorising.

## Strongly connected components (Kosaraju)

In a directed graph, a *strongly connected component* (SCC) is a largest group of nodes in which every node can reach every other.

- Cycles are inside SCCs.
- If you shrink each SCC to a single node, what remains has no cycles at all.

That is useful: it changes a messy cyclic dependency graph into a DAG that you can sort topologically.

**Kosaraju's algorithm** finds the SCCs with two depth-first searches:

1. The first search records the nodes in the order in which their searches *finish*.
2. The second search works on the *reversed* graph. It starts new searches from nodes in *reverse* finishing order. Each of those searches collects exactly one SCC.

**Why it works:** the node that finishes last is in a "source" component. In the reversed graph, a search from it cannot leak out into any other component.

```python
--8<-- "dsa/u30_extended.py:scc"
```

**Cost.** **O(V + E).**

*Tarjan's algorithm* finds the same components in a single DFS, using "low-link" values. That is the same idea as the bridge finder below.

## Bridges (critical connections)

A *bridge* is an edge of an undirected graph whose removal disconnects the graph.

During a DFS, record two values for each node:

- its *discovery time*;
- its `low` value: the earliest discovery time reachable from its subtree, by tree edges plus at most one edge back up.

**An edge from u down to its child v is a bridge exactly when `low[v] > disc[u]`.** That means that nothing in v's subtree can get back to u or above without using that edge.

```python
--8<-- "dsa/u30_extended.py:bridges"
```

**Cost.** O(V + E).

What else to know:

- This version is recursive, for clarity. For very large graphs, change it to an explicit stack (lesson 14.1).
- *Articulation points*, nodes whose removal disconnects the graph, use the same values with `low[v] >= disc[u]`.
- The code skips only the *edge* that it came along, not the parent node. That way, two parallel edges between the same pair are handled correctly.

## Eulerian paths (Hierholzer)

An *Eulerian path* uses every edge exactly once. *Hierholzer's algorithm* finds one:

1. Walk from the start, always taking an unused edge, until you get stuck.
2. The node where you got stuck must be the *last* node of the path at that point. So record it, and back up one step.
3. Then try to walk on from there.
4. Recording nodes as they get stuck, and reversing the list, gives the path.

Taking neighbours in alphabetical order gives the alphabetically smallest path.

```python
--8<-- "dsa/u30_extended.py:euler"
```

**Cost.** O(E log E) with the sorting, O(E) without.

**When a path exists.** A directed graph has an Eulerian path only if:

- at most one node has one more edge leaving than arriving (the start);
- at most one node has one more arriving than leaving (the end);
- every other node is balanced;
- all the edges are connected.

## Maximum bipartite matching (Kuhn)

There are two groups, for example workers and jobs, and edges that say who can do what. Each worker can take at most one job, and each job at most one worker. What is the largest number of pairs?

*Kuhn's algorithm* tries to place each worker in turn, by searching for an *augmenting path*: either a job that is free, or a job whose current worker can be moved to a different job, recursively,
which frees this one.

```python
--8<-- "dsa/u30_extended.py:matching"
```

**Cost.** O(V · E). Larger instances use network flow algorithms, which are mentioned in the reference notes.

All four algorithms are checked against brute force (reachability sets, removing each edge in turn, listing matchings) on random graphs. They are also checked against NetworkX's own
strongly-connected-components, bridges, Eulerian path and Hopcroft–Karp matching functions.

## The kinds of advanced graph problems

| Kind | Examples | Algorithm |
| --- | --- | --- |
| **Mutual reachability** | "which nodes can all reach each other?"; shrinking cycles before a topological sort | SCCs |
| **Critical edges and nodes** | "which connections are critical?"; "which servers, if they fail, split the network?" | bridges and articulation points |
| **Use every edge once** | itineraries from a pile of tickets; arranging dominoes or pairs end to end; De Bruijn sequences | Eulerian paths |
| **Pairing** | assign people to tasks, students to seats, with compatibility edges | bipartite matching |

## Spotting it in a problem

| Words in the problem | Tool |
| --- | --- |
| "**critical connection**", "**bridge**", "**single point of failure**" | low-link values |
| "**use every ticket**", "**every edge exactly once**", "**arrange the pairs so each ends where the next begins**" | Eulerian path |
| "**strongly connected**", "**mutually reachable**", cycles in a directed graph that need collapsing | SCCs |
| "**maximum number of pairs**" between two groups with a compatibility relation | matching |

## Worked problems

### LeetCode 1192 · Critical Connections in a Network (Hard)

n servers are connected by undirected cables into one network. A *critical connection* is a cable whose removal leaves some servers unable to reach others. Return all of them.

**That is exactly the definition of a bridge.** So the solution is the bridge finder above, called on the cables.

**Cost.** Removing each cable and checking connectivity would be O(E · (V + E)). Low-link values do it in one DFS: O(V + E).

**The recursion limit.** With up to 10⁵ servers, the recursive version would hit Python's recursion limit. For a real submission, either raise the limit, or change the DFS to an explicit stack.

The tests compare the answer with NetworkX's bridge finder.

### LeetCode 332 · Reconstruct Itinerary (Hard)

You get airline tickets `[from, to]`, all belonging to one traveller who started at `"JFK"`. Use every ticket exactly once, and return the itinerary. If several are possible, return the
alphabetically smallest.

**Every ticket is a directed edge that must be used exactly once, starting from `"JFK"`.** That is an Eulerian path. Hierholzer's algorithm, with neighbours taken in alphabetical order, gives the
smallest one.

**Why can a plain greedy walk not do it?** A walk that always takes the alphabetically smallest ticket can go into a dead end before it uses every ticket. Hierholzer handles that naturally: the dead
end is recorded as the *end* of the path, and the walk continues from earlier nodes.

```python
--8<-- "dsa/worked/l33_1.py:lc332"
```

**Cost.** O(E log E) for sorting the tickets.

The tests check that the answer starts at `"JFK"`, uses every ticket exactly once, and equals the smallest valid itinerary found by trying every order on small inputs.

### LeetCode 2097 · Valid Arrangement of Pairs (Hard)

You get pairs `[start, end]` of numbers. Arrange all of them in an order where each pair's end equals the next pair's start. A valid arrangement is promised to exist.

**Each pair is a directed edge** from its start to its end. A valid arrangement is an Eulerian path.

**The only extra step is finding where it begins:**

- If some number has one more pair leaving it than arriving, the path must start there.
- If every number is balanced, the path is a cycle, and it can start anywhere.

```python
--8<-- "dsa/worked/l33_1.py:lc2097"
```

**Cost.** O(E log E), with the sorting inside `eulerian_path`. (The sorting is not needed here, because any arrangement is accepted. But it does no harm.)

**The recursion limit.** With up to 10⁵ pairs, the iterative form of Hierholzer used here avoids it.

The tests check that the answer uses every pair exactly once, and that consecutive pairs connect.

## Mistakes people make

1. **In Kosaraju, searching the original graph in the second pass, or using the wrong order.** It merges components that should not be merged.
2. **In the bridge finder, skipping the parent *node* instead of the parent *edge*.** It gets parallel edges wrong. **Using `>=` instead of `>`** finds articulation points, not bridges.
3. **In Eulerian paths, taking the greedy smallest edge without backtracking.** It gets stuck in dead ends. **Starting from the wrong node** fails when the graph is not balanced.
4. **Recursive versions of all of these.** They hit Python's recursion limit on large inputs.

## Practice

--8<-- "practice-33.1.md"

## Check yourself

??? question "When is the tree edge from u to child v a bridge?"
    When `low[v] > disc[u]`. Then nothing in v's subtree can reach u, or an earlier node, without that edge.

??? question "Why does Hierholzer's algorithm record a node when it gets stuck there?"
    Getting stuck means that every edge out of that node is used. So it must come last among the remaining part of the path.

??? question "Where must an Eulerian path in a directed graph start?"
    At the node with one more outgoing than incoming edge, if there is one. Otherwise anywhere, because the path is then a cycle.

## Follow-ups interviewers ask

??? question "What's the difference between a bridge and an articulation point?"
    A bridge is an edge whose removal disconnects the graph. An articulation point is a node whose removal does. Both are found with the same discovery-time DFS, with
    slightly different conditions.

??? question "When does a graph have an Euler path?"
    For a connected undirected graph: when zero or two nodes have odd degree. For a directed graph: when at most one node has one more out-edge than in-edges, at most one
    has one more in-edge, and all others balance.

??? question "Why does Hierholzer's algorithm add nodes to the path when it backtracks?"
    A node is only finished when all its edges are used. Adding it on the way back builds the path in reverse, and it correctly joins in any detours.
<div class="done-box" data-lesson="33.1"></div>
