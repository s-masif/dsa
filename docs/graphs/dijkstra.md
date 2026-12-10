# 24.1 Dijkstra's algorithm

*Core · about 70 minutes · builds on [19.1](../trees/heaps.md), [21.2](bfs-dfs.md)*

Breadth-first search finds the route with the fewest *edges*. On a map, that's rarely what you want. Two short roads can easily beat one
long one, so the question becomes: what's the route with the smallest *total length*? When every edge has a weight, BFS no longer works,
because the first time it reaches a place isn't necessarily along the cheapest route.

Dijkstra's algorithm, published by Edsger Dijkstra in 1959, answers that question for graphs whose weights are never negative. It's one of
the most famous algorithms in computing, it runs inside every route planner, and it's a heap problem at heart: the heap from lesson 19.1
always tells it which place to deal with next. This lesson explains the algorithm, the argument for why it's right (which is also the reason
it fails with negative weights), and the surprising range of problems that turn out to be Dijkstra in disguise.

## The idea: settle the closest place first

Keep a *tentative* distance for every node: infinity at the start, except 0 for the source. Then repeat one step. Take the node with the
smallest tentative distance that hasn't been dealt with yet, and declare that distance *final*; the node is now *settled*. Then look at its
edges. If going through this node gives a neighbour a shorter distance than the neighbour currently has, lower the neighbour's distance. That
step is called *relaxing* an edge.

Why is the smallest tentative distance final? Suppose node u has the smallest tentative distance among the unsettled nodes. Any other route to u
would have to leave the settled region somewhere, through some unsettled node x, and x's distance is already at least u's. With non-negative
weights, the rest of that route from x to u can only add to the total, never subtract. So no other route can beat u's current distance.

A min-heap of (distance, node) pairs finds the closest unsettled node quickly.

<div class="stepper" data-trace="dijkstra"></div>

```python
--8<-- "dsa/u21_graphs.py:dijkstra"
```

Python's `heapq` can't lower the priority of an item already in the heap. So when a node's distance improves, we simply push a new entry, and
when an entry comes out of the heap with a distance larger than the node's current best, we know it's outdated and skip it. This "lazy deletion"
is the standard way to write Dijkstra in Python.

Each edge can cause at most one push, so the heap holds O(E) entries, and the whole algorithm takes **O(E log E), which is O(E log V)**, with
O(V + E) memory. The tests compare it with Floyd–Warshall (lesson 24.3) on 400 random weighted graphs, and with NetworkX's own Dijkstra.

## When it fails

The argument above used one assumption: extending a route never makes it cheaper. A *negative* edge breaks that. A node settled early might later
become reachable more cheaply through a negative edge, and Dijkstra would never go back to fix it. The answers it returns are then simply wrong,
with no error. For graphs with negative weights, use Bellman–Ford (lesson 24.3). For weights that are only 0 or 1, a simpler deque-based search does
the job in O(V + E) (lesson 24.2).

## The kinds of Dijkstra problems

**Plain shortest distances.** One source, non-negative weights, distances to everywhere or to one target. If you only need one target, stop as soon as
it's popped from the heap, because popped means settled.

**Recovering the route.** Store `previous[v] = u` whenever relaxing u → v improves v, then walk backwards from the target.

**A different way of adding up.** The algorithm doesn't need the route's cost to be a *sum*. It works for any cost where extending a route never makes it
cheaper. The cost can be the *largest* edge on the route (the hardest climb, the highest water), or a *product* of probabilities that are at most 1, where you
want the largest product instead of the smallest sum. Three of the worked problems below are this kind, and noticing it is the whole trick.

**Grids and states.** The nodes don't have to be written down. Cells of a grid, or (position, something) states, work fine, with neighbours computed on the
fly, exactly as in BFS.

**With a limit on the number of steps.** "Cheapest route with at most k stops" breaks plain Dijkstra, because a more expensive route with fewer stops might be
the one that fits the limit. Lesson 24.3 handles it with Bellman–Ford.

## Spotting it in a problem

Look for a **weighted** graph or grid (lengths, times, costs, efforts, probabilities) and a question about the **cheapest**, **fastest**, **shortest** or
**most likely** route. Check that weights can't be negative. Then check how costs combine: if extending a route can never make it better, Dijkstra applies,
whatever the combining rule is.

## Worked problems

### LeetCode 743 · Network Delay Time (Medium)

A network has n nodes, numbered 1 to n, and directed edges `times[i] = [u, v, w]`: a signal takes w time to travel from u to v. A signal is sent from node k.
How long until every node has received it? Return −1 if some node never does.

Every node receives the signal at its shortest distance from k, and the last one to receive it determines the answer. So run Dijkstra from k and take the
largest distance. If any distance is still infinity, that node is unreachable.

```python
--8<-- "dsa/worked/l24_1.py:lc743"
```

Making the distance list n + 1 long, and ignoring position 0, is a simple way to handle nodes numbered from 1. O(E log V) time. The tests compare it with
NetworkX's shortest-path lengths.

### LeetCode 1631 · Path With Minimum Effort (Medium)

You're hiking on a grid of heights, from the top-left cell to the bottom-right, moving up, down, left or right. A route's *effort* is the largest height
difference between two consecutive cells on it. Find the least effort possible.

The cost of a route here isn't a sum, it's a *maximum*. But extending a route can only keep its maximum the same or raise it, never lower it, which is exactly
what Dijkstra needs. So run Dijkstra on the grid with one change in the relax step: the cost of reaching a neighbour is `max(current effort, this step's climb)`
instead of `current distance + weight`.

```python
--8<-- "dsa/worked/l24_1.py:lc1631"
```

As soon as the target cell is popped, its effort is final, so we return straight away. With R × C cells, the time is O(RC log(RC)). Two other good solutions
exist: binary search on the answer (lesson 12.3), checking each candidate effort with a BFS that only takes steps within it, and Union-Find (lesson 23.1),
adding edges in order of their climb until the corners connect. The tests use the binary-search idea as the brute force: try each possible effort in increasing
order and check with NetworkX whether the corners are connected.

### LeetCode 1514 · Path with Maximum Probability (Medium)

An undirected graph has a success probability on each edge. Find the route from `start` to `end` with the highest probability of success, which is the product
of its edges' probabilities. Return 0 if there's no route.

Now we want the *largest* product. Every probability is at most 1, so multiplying by another edge's probability can only keep the product the same or make it
smaller. That's Dijkstra's condition again, turned upside down: always settle the node with the *highest* probability so far. Python's `heapq` pops the smallest,
so push negated probabilities.

```python
--8<-- "dsa/worked/l24_1.py:lc1514"
```

O(E log V) time. If you prefer sums, you can turn this into an ordinary shortest-path problem by using −log(p) as each edge's weight: since every p is at most
1, these weights are non-negative, and the smallest sum of −log(p) is the largest product. The tests compare the function with trying every simple path between
the two nodes in NetworkX.

### LeetCode 778 · Swim in Rising Water (Hard)

An n × n grid holds every number from 0 to n² − 1 once, as the elevation of each cell. At time t, the water level is t, and you can swim between neighbouring cells
if both are at most t. What's the earliest time you can swim from the top-left to the bottom-right?

The earliest time for a route is the highest cell on it, so again the cost of a route is a *maximum*, and Dijkstra works: always extend from the cell whose route
has the lowest maximum so far. The neighbour's cost is `max(current, its elevation)`.

```python
--8<-- "dsa/worked/l24_1.py:lc778"
```

This version marks cells as seen when they're pushed, which is safe here: costs come out of the heap in non-decreasing order, so the first time a cell is pushed,
it's pushed with the smallest possible maximum. O(n² log n) time. Binary search on t, with a flood fill at each step, is the other classic solution, and it's the
brute force in our tests.

## Mistakes people make

Using a plain queue, as in BFS, gives wrong distances on weighted graphs. Not skipping outdated heap entries is still correct but can be much slower. Negative
weights give wrong answers with no error. Marking a node as settled when it's pushed, rather than when it's popped, gives wrong distances in ordinary sum-based
Dijkstra. And forgetting to negate when you want the largest value, as in the probability problem, makes the heap settle the worst node first.

## Practice

--8<-- "practice-24.1.md"

## Check yourself

??? question "In the visual, why does node 1 end at distance 3, not 4?"
    The direct edge 0 → 1 costs 4, but 0 → 2 → 1 costs 1 + 2 = 3. Node 2 is settled first, at distance 1, and its edge relaxes node 1 to 3.

??? question "Why does Dijkstra work when a route's cost is its largest edge instead of the sum?"
    Extending a route can only keep its largest edge the same or raise it, so the closest unsettled node still can't be reached more cheaply later.

??? question "Why does Dijkstra fail with a negative edge?"
    A settled node might later be reachable more cheaply through the negative edge, but Dijkstra never revisits settled nodes.

## Follow-ups interviewers ask

??? question "Why does Dijkstra fail with negative edges?"
    It assumes that once a node is popped, no later path can be shorter. A negative edge found later can break that, so use Bellman–Ford instead.

??? question "How do you return the path, not just the distance?"
    Record each node's predecessor whenever its distance improves, then walk back from the target.

??? question "Your heap can contain stale entries. Is that a problem?"
    No, as long as you skip an entry whose distance is larger than the best known for that node. It adds at most O(E) extra entries, so the cost stays O(E
    log E).
<div class="done-box" data-lesson="24.1"></div>
