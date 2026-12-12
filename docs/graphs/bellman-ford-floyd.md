# 24.3 Bellman–Ford and Floyd–Warshall

*Core · about 55 minutes · builds on [24.1](dijkstra.md)*

Dijkstra's algorithm is fast, but it depends on one assumption: extending a route never makes it cheaper. Real problems sometimes break that assumption, or ask for
more:

- **Negative weights.** A transaction can earn money as well as cost it. So some edges have negative weights.
- **Extra rules.** A problem can add a rule that Dijkstra cannot handle, such as "at most k stops". A more expensive route with fewer stops might be the only one allowed.
- **Every pair.** Sometimes you want the distances between *every* pair of places, not only from one starting point.

This lesson covers the two classic algorithms for those situations:

- ***Bellman–Ford*** is slower than Dijkstra. But it handles negative weights and step limits, and it can detect the "negative cycles" that make shortest paths meaningless.
- ***Floyd–Warshall*** calculates all-pairs distances with three nested loops. It is one of the shortest useful algorithms there is.

The lesson ends with a table for choosing between all the shortest-path methods in this part.

## Bellman–Ford: relax every edge, again and again

A shortest route that does not go round in circles visits each node at most once. So it uses at most V − 1 edges.

Now imagine relaxing *every* edge in the graph, once each, in any order:

- After that round, every route of one edge has been considered.
- After a second round, every route of two edges.
- After V − 1 rounds, every route of up to V − 1 edges. So every shortest route has been found.

```python
--8<-- "dsa/u21_graphs.py:bellman-ford"
```

**Cost.** V − 1 rounds of E relaxations each: **O(V · E)**. That is much slower than Dijkstra's O(E log V) on large graphs, but it is correct with negative weights.

### Limiting the number of edges

The round structure gives Bellman–Ford a useful extra power: **after k rounds, the distances are the best routes that use *at most k edges*.** That answers "cheapest route with at most
k stops" directly.

**There is one subtlety, and it is why the code keeps a copy called `prev`.**

- Suppose that, within one round, an edge u → v is relaxed.
- Then, later in the same round, an edge v → w uses the *new* value of v.
- The round has extended a route by two edges, which breaks the limit.

Relaxing only from the previous round's values keeps each round to exactly one more edge. (For the plain shortest-path version, this does not matter. For limits, it is essential.)

The tests check the limited version against a brute force over all walks of up to k edges.

### Detecting negative cycles

If a cycle has a negative total weight, going round it again and again makes routes cheaper forever. So "the shortest route" does not exist for any node that can reach it.

Bellman–Ford can detect this. After V − 1 rounds, every true shortest route is final. So if any edge can *still* be relaxed, there must be a negative cycle. The function returns that as
a second value.

The tests check it against NetworkX's negative-cycle detection.

## Floyd–Warshall: all pairs at once

To get the shortest distance between every pair of nodes, Floyd–Warshall grows the set of nodes that routes are allowed to pass *through*:

1. At first, routes cannot pass through anything. So the distances are just the direct edges.
2. Then allow node 0 as a stopover. For every pair (i, j), check whether going i → 0 → j is shorter than the best so far.
3. Then also allow node 1, and so on.
4. After allowing all V nodes, every route is allowed, and the distances are final.

```python
--8<-- "dsa/u21_graphs.py:floyd"
```

**Cost.** **O(V³) time and O(V²) memory.** That is fine for a few hundred nodes.

**The loop order is important.** The stopover node `k` must be the *outer* loop. The algorithm is correct only if it finishes all pairs for one stopover before it moves to the next.

**It works with negative edges too.** A negative cycle shows up as a negative value on the diagonal, `dist[i][i] < 0`.

## Choosing a shortest-path algorithm

The choice depends on two things: what the weights look like, and how many sources you need.

| Weights | Sources | Algorithm | Cost |
| --- | --- | --- | --- |
| all equal | one | BFS | O(V + E) |
| only 0 and 1 | one | 0-1 BFS | O(V + E) |
| any non-negative | one | Dijkstra | O(E log V) |
| negative, or a limit on the number of edges | one | Bellman–Ford | O(V · E) |
| any | all pairs, small graph | Floyd–Warshall | O(V³) |
| non-negative | all pairs, large graph | Dijkstra from every node (usually better) | O(V · E log V) |

## Spotting it in a problem

| Words in the problem | Algorithm |
| --- | --- |
| "**at most k stops**", "**at most k edges**", "**within k steps**" | Bellman–Ford with k rounds |
| **negative** weights, **profits**, **exchange rates** (where a profitable loop is a negative cycle after taking logarithms) | Bellman–Ford |
| "**every pair**", "**for each city, how many others within distance d**", with V in the hundreds | Floyd–Warshall |

## Worked problems

### LeetCode 787 · Cheapest Flights Within K Stops (Medium)

There are n cities, and flights `[from, to, price]`. Find the cheapest price from `src` to `dst` with at most k stops in between, or −1 if there is no such route.

**At most k stops means at most k + 1 flights.**

**Why not Dijkstra?**

- Dijkstra settles each city at its cheapest price.
- But the cheapest route to a city might use too many flights. A slightly more expensive route with fewer flights might be the one that leads to `dst` within the limit.
- Dijkstra would throw that second route away.

**Bellman–Ford with k + 1 rounds keeps exactly the correct information:** after round r, the best price to each city using at most r flights.

```python
--8<-- "dsa/worked/l24_3.py:lc787"
```

**Cost.** O(k · E) time. That is small here, because k is less than n.

**The `prev` copy inside `bellman_ford` keeps each round to one more flight.** Without it, two of this problem's three examples give the wrong answer.

A modified Dijkstra over (city, stops used) states also works.

The tests compare the function with a brute force that tracks the cheapest walk of each exact length, up to k + 1 flights.

### LeetCode 1334 · Find the City With the Smallest Number of Neighbors at a Threshold Distance (Medium)

There are n cities, and two-way roads with lengths. For each city, count the other cities reachable within `distanceThreshold`. Return the city with the smallest count. If several cities tie,
return the one with the largest number.

**We need distances from *every* city, and n is at most 100.** So Floyd–Warshall is a natural fit: O(n³) is a million steps.

1. Add each road in both directions.
2. Run Floyd–Warshall.
3. Count.

**The tie-breaking rule** is handled by comparing with `<=` while going through the cities in increasing order. So a later city with an equal count replaces an earlier one.

```python
--8<-- "dsa/worked/l24_3.py:lc1334"
```

**Cost.** O(n³) time and O(n²) memory.

Running Dijkstra from every city also works, at O(n · E log n). Our tests use it as the independent check, through NetworkX.

## Mistakes people make

1. **Relaxing from the current round's values in a limited Bellman–Ford.** One round can then add several edges, which breaks the limit.
2. **Running only V − 2 rounds, or forgetting the extra check.** It misses negative cycles.
3. **Putting the stopover loop `k` inside the other loops in Floyd–Warshall.** It gives wrong answers.
4. **Forgetting to add two-way roads in both directions.** It halves the graph.
5. **Using Dijkstra with a stop limit.** It throws away routes that the limit needs.

## Practice

--8<-- "practice-24.3.md"

## Check yourself

??? question "Why does Bellman–Ford need V − 1 rounds?"
    A shortest route without cycles has at most V − 1 edges. Each round extends the known best routes by one edge.

??? question "Why must the stopover loop be the outermost loop in Floyd–Warshall?"
    The algorithm finishes every pair for stopovers 0..k − 1 before it uses k. With another order, a pair might use k before the routes to and from k are final.

??? question "Why does Cheapest Flights Within K Stops need the `prev` copy?"
    Without it, an edge relaxed early in a round can be used again later in the same round. So one round can add several flights, which breaks the limit.

## Follow-ups interviewers ask

??? question "How do you detect a negative cycle with Bellman–Ford?"
    Run one more round after V − 1 rounds. If any distance still improves, a negative cycle can be reached.

??? question "Why does Cheapest Flights copy the distances before each round?"
    So that each round uses only paths with one more edge than the last. Without the copy, a round can chain several edges, and break the 'at most k stops' limit.

??? question "When is Floyd–Warshall a good choice?"
    For all-pairs distances on a small graph, roughly up to a few hundred nodes. It is O(V³), but very short to write.
<div class="done-box" data-lesson="24.3"></div>
