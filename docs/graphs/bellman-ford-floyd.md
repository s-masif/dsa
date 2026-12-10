# 24.3 Bellman–Ford and Floyd–Warshall

*Core · about 55 minutes · builds on [24.1](dijkstra.md)*

Dijkstra's algorithm is fast, but it rests on one assumption: extending a route never makes it cheaper. Real problems sometimes break
that assumption. A transaction can earn money as well as cost it, so some edges have negative weights. Or a problem adds a rule Dijkstra
can't handle, such as "at most k stops", where a more expensive route with fewer stops might be the only one allowed. And sometimes you
want the distances between *every* pair of places, not just from one starting point.

This lesson covers the two classic algorithms for those situations. Bellman–Ford is slower than Dijkstra but handles negative weights,
step limits, and can detect the "negative cycles" that make shortest paths meaningless. Floyd–Warshall computes all-pairs distances with
three nested loops, and it's one of the shortest useful algorithms there is. The lesson ends with a table for choosing between all the
shortest-path methods in this part.

## Bellman–Ford: relax every edge, again and again

A shortest route that doesn't go round in circles visits each node at most once, so it uses at most V − 1 edges. Now picture relaxing
*every* edge in the graph, once each, in any order. After that round, every route of one edge has been taken into account. After a second
round, every route of two edges. After V − 1 rounds, every route of up to V − 1 edges, and therefore every shortest route, has been found.

```python
--8<-- "dsa/u21_graphs.py:bellman-ford"
```

That's V − 1 rounds of E relaxations each, so **O(V · E)**, much slower than Dijkstra's O(E log V) on large graphs, but correct with negative
weights.

### Limiting the number of edges

The round structure gives Bellman–Ford a useful extra power: after k rounds, the distances are the best routes using *at most k edges*. That
answers "cheapest route with at most k stops" directly. There's one subtlety, and it's why the code keeps a copy called `prev`. Within one round,
if an edge u → v is relaxed and then, later in the same round, an edge v → w uses the *new* value of v, the round has extended a route by two edges,
breaking the limit. Relaxing only from the previous round's values keeps each round to exactly one more edge. (For the plain shortest-path
version this doesn't matter, but for limits it's essential.) The tests check the limited version against a brute force over all walks of up to k
edges.

### Detecting negative cycles

If a cycle has a negative total weight, going round it again and again makes routes cheaper forever, so "the shortest route" doesn't exist for any
node that can reach it. Bellman–Ford can detect this: after V − 1 rounds every true shortest route is final, so if any edge can *still* be relaxed,
there must be a negative cycle. The function returns that as a second value. The tests check it against NetworkX's negative-cycle detection.

## Floyd–Warshall: all pairs at once

To get the shortest distance between every pair of nodes, Floyd–Warshall grows the set of nodes that routes are allowed to pass *through*. At first,
routes can't pass through anything, so the distances are just the direct edges. Then allow node 0 as a stopover: for every pair (i, j), check whether
going i → 0 → j is shorter than the best so far. Then also allow node 1, and so on. After allowing all V nodes, every route is allowed, and the
distances are final.

```python
--8<-- "dsa/u21_graphs.py:floyd"
```

**O(V³) time and O(V²) memory**, fine for a few hundred nodes. The loop order matters: the stopover node `k` must be the *outer* loop, because the
algorithm's correctness depends on finishing all pairs for one stopover before moving to the next. It works with negative edges too, and a negative
cycle shows up as a negative value on the diagonal, `dist[i][i] < 0`.

## Choosing a shortest-path algorithm

The choice depends on two things: what the weights look like, and how many sources you need. With all weights equal and one source, use BFS, O(V + E).
With weights of only 0 and 1, use 0-1 BFS, O(V + E). With any non-negative weights and one source, use Dijkstra, O(E log V). With negative weights, or a
limit on the number of edges, and one source, use Bellman–Ford, O(V · E). For all pairs on a small graph, use Floyd–Warshall, O(V³); for all pairs on a
large graph with non-negative weights, running Dijkstra from every node, O(V · E log V), is usually better.

## Spotting it in a problem

"**At most k stops**", "**at most k edges**", "**within k steps**": Bellman–Ford with k rounds. **Negative** weights, **profits**, **exchange rates**
(where a profitable loop is a negative cycle after taking logarithms): Bellman–Ford. "**Every pair**", "**for each city, how many others within distance
d**", with V in the hundreds: Floyd–Warshall.

## Worked problems

### LeetCode 787 · Cheapest Flights Within K Stops (Medium)

There are n cities and flights `[from, to, price]`. Find the cheapest price from `src` to `dst` with at most k stops in between, or −1 if there's no such
route.

At most k stops means at most k + 1 flights. Why not Dijkstra? Because Dijkstra settles each city at its cheapest price, and the cheapest route to a city
might use too many flights, while a slightly more expensive route with fewer flights is the one that leads to `dst` within the limit. Dijkstra would throw
that second route away. Bellman–Ford with k + 1 rounds keeps exactly the right information: after round r, the best price to each city using at most r
flights.

```python
--8<-- "dsa/worked/l24_3.py:lc787"
```

O(k · E) time, which is small here, since k is less than n. The `prev` copy inside `bellman_ford` is what keeps each round to one more flight; without it, two of this
problem's three examples give the wrong answer. A modified Dijkstra over (city, stops used) states also works. The tests compare the function with a brute force that
tracks the cheapest walk of each exact length, up to k + 1 flights.

### LeetCode 1334 · Find the City With the Smallest Number of Neighbors at a Threshold Distance (Medium)

There are n cities and two-way roads with lengths. For each city, count the other cities reachable within `distanceThreshold`. Return the city with the
smallest count; if several cities tie, return the one with the largest number.

We need distances from *every* city, and n is at most 100, so Floyd–Warshall is a natural fit: O(n³) is a million steps. Add each road in both directions,
run it, and count. The tie-breaking rule is handled by comparing with `<=` while going through the cities in increasing order, so a later city with an
equal count replaces an earlier one.

```python
--8<-- "dsa/worked/l24_3.py:lc1334"
```

O(n³) time and O(n²) memory. Running Dijkstra from every city also works, at O(n · E log n), and it's what our tests use as the independent check, through
NetworkX.

## Mistakes people make

Relaxing from the current round's values in a limited Bellman–Ford lets one round add several edges and breaks the limit. Running only V − 2 rounds, or
forgetting the extra check, misses negative cycles. Putting the stopover loop `k` inside the other loops in Floyd–Warshall gives wrong answers. Forgetting
to add two-way roads in both directions halves the graph. And using Dijkstra with a stop limit throws away routes that the limit needs.

## Practice

--8<-- "practice-24.3.md"

## Check yourself

??? question "Why does Bellman–Ford need V − 1 rounds?"
    A shortest route without cycles has at most V − 1 edges, and each round extends the known best routes by one edge.

??? question "Why must the stopover loop be the outermost loop in Floyd–Warshall?"
    The algorithm finishes every pair for stopovers 0..k − 1 before using k. With another order, a pair might use k before the routes to and from k are final.

??? question "Why does Cheapest Flights Within K Stops need the `prev` copy?"
    Without it, an edge relaxed early in a round can be used again later in the same round, so one round can add several flights and break the limit.

## Follow-ups interviewers ask

??? question "How do you detect a negative cycle with Bellman–Ford?"
    Run one more round after V − 1 rounds. If any distance still improves, a negative cycle can be reached.

??? question "Why does Cheapest Flights copy the distances before each round?"
    So each round uses only paths with one more edge than the last. Without the copy, a round can chain several edges and break the 'at most k stops'
    limit.

??? question "When is Floyd–Warshall a good choice?"
    For all-pairs distances on a small graph, roughly up to a few hundred nodes, since it's O(V³) but very short to write.
<div class="done-box" data-lesson="24.3"></div>
