# 24.1 Dijkstra's algorithm

*Core · about 70 minutes · builds on [19.1](../trees/heaps.md), [21.2](bfs-dfs.md)*

Breadth-first search finds the route with the fewest *edges*. On a map, that is rarely what you want. Two short roads can easily be better than one long one. So the
question becomes: what is the route with the smallest *total length*?

When every edge has a weight, BFS no longer works. The first time it reaches a place is not always along the cheapest route.

*Dijkstra's algorithm*, published by Edsger Dijkstra in 1959, answers that question for graphs whose weights are never negative.

- It is one of the most famous algorithms in computing, and it runs inside every route planner.
- It is a heap problem at heart: the heap from lesson 19.1 always tells it which place to deal with next.

This lesson explains:

- the algorithm;
- the argument for why it is correct (which is also the reason why it fails with negative weights);
- the surprising range of problems that are Dijkstra in disguise.

## The idea: settle the closest place first

Keep a *tentative* distance for every node: infinity at the start, except 0 for the source. Then repeat one step:

1. Take the node with the smallest tentative distance that has not been dealt with yet.
2. Declare that distance *final*. The node is now *settled*.
3. Look at its edges. If going through this node gives a neighbour a shorter distance than the neighbour currently has, lower the neighbour's distance. That step is called *relaxing* an
   edge.

**Why is the smallest tentative distance final?** Suppose that node u has the smallest tentative distance among the unsettled nodes.

- Any other route to u would have to leave the settled region somewhere, through some unsettled node x.
- x's distance is already at least u's.
- With non-negative weights, the rest of that route, from x to u, can only add to the total. It can never subtract.

So no other route can be better than u's current distance.

A min-heap of (distance, node) pairs finds the closest unsettled node quickly.

<div class="stepper" data-trace="dijkstra"></div>

```python
--8<-- "dsa/u21_graphs.py:dijkstra"
```

**Lazy deletion.** Python's `heapq` cannot lower the priority of an item that is already in the heap. So:

- when a node's distance improves, we simply push a new entry;
- when an entry comes out of the heap with a distance larger than the node's current best, we know that it is out of date, and we skip it.

This "lazy deletion" is the standard way to write Dijkstra in Python.

**Cost.** Each edge can cause at most one push. So the heap holds O(E) entries, and the whole algorithm takes **O(E log E), which is O(E log V)**, with O(V + E) memory.

The tests compare it with Floyd–Warshall (lesson 24.3) on 400 random weighted graphs, and with NetworkX's own Dijkstra.

## When it fails

The argument above used one assumption: extending a route never makes it cheaper.

**A *negative* edge breaks that.** A node settled early might later become reachable more cheaply through a negative edge. Dijkstra would never go back to fix it. The answers that it
returns are then simply wrong, with no error.

- For graphs with negative weights, use Bellman–Ford (lesson 24.3).
- For weights that are only 0 or 1, a simpler deque-based search does the job in O(V + E) (lesson 24.2).

## The kinds of Dijkstra problems

**Plain shortest distances.** One source, non-negative weights, and distances to everywhere or to one target. If you only need one target, stop as soon as it is popped from the heap,
because popped means settled.

**Recovering the route.** Store `previous[v] = u` whenever relaxing u → v improves v. Then walk backwards from the target.

**A different way of adding up.** The algorithm does not need the route's cost to be a *sum*. It works for any cost where extending a route never makes it cheaper. For example:

- the *largest* edge on the route (the hardest climb, the highest water);
- a *product* of probabilities that are at most 1, where you want the largest product instead of the smallest sum.

Three of the worked problems below are this kind. Noticing it is the whole trick.

**Grids and states.** The nodes do not have to be written down. Cells of a grid, or (position, something) states, work well, with neighbours calculated when needed, exactly as in BFS.

**With a limit on the number of steps.** "Cheapest route with at most k stops" breaks plain Dijkstra. A more expensive route with fewer stops might be the one that fits the limit.
Lesson 24.3 handles it with Bellman–Ford.

## Spotting it in a problem

1. **Look for** a **weighted** graph or grid (lengths, times, costs, efforts, probabilities), and a question about the **cheapest**, **fastest**, **shortest** or **most likely** route.
2. **Check** that weights cannot be negative.
3. **Then check how costs combine.** If extending a route can never make it better, Dijkstra applies, whatever the combining rule is.

## Worked problems

### LeetCode 743 · Network Delay Time (Medium)

A network has n nodes, numbered 1 to n, and directed edges `times[i] = [u, v, w]`: a signal takes w time to travel from u to v. A signal is sent from node k. How long until every node has
received it? Return −1 if some node never does.

Every node receives the signal at its shortest distance from k. The last one to receive it gives the answer. So:

1. Run Dijkstra from k.
2. Take the largest distance.
3. If any distance is still infinity, that node is unreachable.

```python
--8<-- "dsa/worked/l24_1.py:lc743"
```

**Nodes numbered from 1.** Making the distance list n + 1 long, and ignoring position 0, is a simple way to handle them.

**Cost.** O(E log V) time.

The tests compare it with NetworkX's shortest-path lengths.

### LeetCode 1631 · Path With Minimum Effort (Medium)

You are hiking on a grid of heights, from the top-left cell to the bottom-right, moving up, down, left or right. A route's *effort* is the largest height difference between two consecutive
cells on it. Find the least effort possible.

**The cost of a route here is not a sum; it is a *maximum*.** But extending a route can only keep its maximum the same or raise it, never lower it. That is exactly what Dijkstra needs.

So run Dijkstra on the grid, with one change in the relax step. The cost of reaching a neighbour is `max(current effort, this step's climb)`, instead of `current distance + weight`.

```python
--8<-- "dsa/worked/l24_1.py:lc1631"
```

As soon as the target cell is popped, its effort is final. So we return immediately.

**Cost.** With R × C cells, the time is O(RC log(RC)).

**Two other good solutions exist:**

- binary search on the answer (lesson 12.3), checking each candidate effort with a BFS that only takes steps within it;
- Union-Find (lesson 23.1), adding edges in order of their climb until the corners connect.

The tests use the binary-search idea as the brute force: try each possible effort in increasing order, and check with NetworkX whether the corners are connected.

### LeetCode 1514 · Path with Maximum Probability (Medium)

An undirected graph has a success probability on each edge. Find the route from `start` to `end` with the highest probability of success. That is the product of its edges' probabilities.
Return 0 if there is no route.

**Now we want the *largest* product.** Every probability is at most 1. So multiplying by another edge's probability can only keep the product the same, or make it smaller. That is Dijkstra's
condition again, turned upside down: always settle the node with the *highest* probability so far.

Python's `heapq` pops the smallest. So push negated probabilities.

```python
--8<-- "dsa/worked/l24_1.py:lc1514"
```

**Cost.** O(E log V) time.

**If you prefer sums,** you can change this into an ordinary shortest-path problem: use −log(p) as each edge's weight.

- Every p is at most 1, so these weights are non-negative.
- The smallest sum of −log(p) is the largest product.

The tests compare the function with trying every simple path between the two nodes in NetworkX.

### LeetCode 778 · Swim in Rising Water (Hard)

An n × n grid holds every number from 0 to n² − 1 once, as the elevation of each cell. At time t, the water level is t. You can swim between neighbouring cells if both are at most t. What is
the earliest time at which you can swim from the top-left to the bottom-right?

**The earliest time for a route is the highest cell on it.** So again, the cost of a route is a *maximum*, and Dijkstra works. Always extend from the cell whose route has the lowest maximum so
far. The neighbour's cost is `max(current, its elevation)`.

```python
--8<-- "dsa/worked/l24_1.py:lc778"
```

**This version marks cells as seen when they are pushed.** That is safe here. Costs come out of the heap in non-decreasing order. So the first time a cell is pushed, it is pushed with the
smallest possible maximum.

**Cost.** O(n² log n) time.

Binary search on t, with a flood fill at each step, is the other classic solution. It is the brute force in our tests.

## Mistakes people make

1. **Using a plain queue, as in BFS.** It gives wrong distances on weighted graphs.
2. **Not skipping out-of-date heap entries.** It is still correct, but it can be much slower.
3. **Negative weights.** They give wrong answers, with no error.
4. **Marking a node as settled when it is pushed, not when it is popped.** In ordinary sum-based Dijkstra, it gives wrong distances.
5. **Forgetting to negate when you want the largest value,** as in the probability problem. The heap then settles the worst node first.

## Practice

--8<-- "practice-24.1.md"

## Check yourself

??? question "In the visual, why does node 1 end at distance 3, not 4?"
    The direct edge 0 → 1 costs 4, but 0 → 2 → 1 costs 1 + 2 = 3. Node 2 is settled first, at distance 1, and its edge relaxes node 1 to 3.

??? question "Why does Dijkstra work when a route's cost is its largest edge instead of the sum?"
    Extending a route can only keep its largest edge the same, or raise it. So the closest unsettled node still cannot be reached more cheaply later.

??? question "Why does Dijkstra fail with a negative edge?"
    A settled node might later be reachable more cheaply through the negative edge. But Dijkstra never visits settled nodes again.

## Follow-ups interviewers ask

??? question "Why does Dijkstra fail with negative edges?"
    It assumes that when a node is popped, no later path can be shorter. A negative edge found later can break that. So use Bellman–Ford instead.

??? question "How do you return the path, not just the distance?"
    Record each node's predecessor whenever its distance improves. Then walk back from the target.

??? question "Your heap can contain stale entries. Is that a problem?"
    No, as long as you skip an entry whose distance is larger than the best known for that node. It adds at most O(E) extra entries, so the cost stays O(E log E).
<div class="done-box" data-lesson="24.1"></div>
