# 25.1 Minimum spanning trees

*Core · about 45 minutes · builds on [19.1](../trees/heaps.md), [23.1](union-find.md), [24.1](dijkstra.md)*

Suppose that you must connect a set of houses to a network. For every pair of houses, you know the cost of running a cable between them. You do not need a direct
cable between every pair. You only need every house to be connected to every other one *somehow*, through any chain of cables. What is the cheapest set of cables
that does it?

**The answer is always a tree.** If your cables contained a cycle, you could remove the most expensive cable on the cycle, and everything would still be connected,
more cheaply. So the cheapest network that connects all n houses:

- uses exactly n − 1 cables;
- has no cycles.

That is a *spanning tree*, of minimum total cost: a *minimum spanning tree*.

This lesson presents the two classic ways to find one, *Kruskal's algorithm* and *Prim's algorithm*. It also presents the single idea that explains why both are
correct: the *cut property*.

## Kruskal: cheapest edges first, skipping cycles

1. Sort all the edges from cheapest to most expensive.
2. Go through them in that order.
3. Take each edge, unless its two ends are already connected by the edges that you have taken.

Union-Find (lesson 23.1) answers "already connected?" in nearly O(1). Its `union` method returns `False` exactly when an edge would close a cycle.

```python
--8<-- "dsa/u21_graphs.py:kruskal"
```

**Cost.** Sorting is the largest part, so the cost is **O(E log E)**. The loop stops early when it has taken n − 1 edges, because a spanning tree cannot have more.

## Why the greedy choice is safe: the cut property

Kruskal takes the cheapest available edge without looking ahead. Why can that not go wrong? The argument is short, and worth knowing.

1. **Split the nodes into any two groups.** That split is called a *cut*.
2. **Any spanning tree must contain at least one edge that crosses between the two groups.** Otherwise, the groups would not be connected.
3. **Take a minimum spanning tree that does *not* contain the cheapest crossing edge e.** Add e to it. That makes a cycle, and the cycle must cross the cut a second
   time, through some other edge f.
4. **Remove f.** The result is still a spanning tree. And e is no more expensive than f, so it costs no more.

So there is always a minimum spanning tree that contains the cheapest edge across any cut.

**Why this makes Kruskal correct.** Each edge that Kruskal accepts is the cheapest edge joining two groups that are not yet connected. That is the cheapest edge across the
cut that separates one of those groups from everything else. So every edge that it takes is safe.

The tests check both algorithms against a brute force that tries every set of n − 1 edges on small random connected graphs, and against NetworkX's own minimum spanning tree.

## Prim: grow one tree from a starting node

Prim's algorithm builds the tree outwards from one node. At each step, it adds the cheapest edge that connects a node *inside* the tree to a node *outside* it. By the cut
property (with the cut being "the tree so far" versus "everything else"), that edge is always safe.

**The code looks very like Dijkstra's algorithm, with one difference that is easy to miss:** the priority of a node is the cost of the *single edge* that would attach it to the
tree, not the length of a whole path from the start.

```python
--8<-- "dsa/u21_graphs.py:prim"
```

**Cost.** With a heap, it is also **O(E log E)**.

**Prim suits *dense* graphs,** where nearly every pair of nodes has an edge. An example is points on a plane, where any two points can be joined.

- There, building and sorting every edge for Kruskal is heavy.
- A version of Prim without a heap runs in O(V²). That is as good as possible when E is close to V².

The worked problem below uses that version.

## The kinds of spanning-tree problems

**Cheapest way to connect everything.** Houses and cables, cities and roads, points on a plane. The plain minimum spanning tree.

**Connect everything, starting from some fixed connections.** Some cables already exist, for free. Union them first, then run Kruskal on the rest.

**Optional "wells" or "power stations".** Sometimes each node can either be connected to the network, or have its own supply at some cost. Add a pretend node that stands for
"own supply", joined to each real node by an edge with that cost. Then find the spanning tree of the bigger graph.

**Which edges are critical?**

- An edge is in *every* minimum spanning tree if removing it makes the total more expensive.
- It is in *some* minimum spanning tree if forcing it in does not make the total more expensive.

Both can be tested by running Kruskal with the edge removed, or forced in.

## Spotting it in a problem

Look for "**connect all**", "**minimum cost to connect**", "**cheapest network**", "**every pair can be joined at cost …**", with an undirected graph, and no requirement about
distances between particular nodes.

If the question is about the shortest route between two nodes, it is a shortest-path problem instead. A minimum spanning tree does not give shortest routes.

## Worked problems

### LeetCode 1584 · Min Cost to Connect All Points (Medium)

You get points on a plane. The cost of connecting two points is the *Manhattan distance* between them, |x₁ − x₂| + |y₁ − y₂|. Return the minimum cost to connect all the points,
so that there is exactly one route between any two.

**"Exactly one route between any two" is another way of saying "a tree".** So this is a minimum spanning tree over the complete graph of the points.

**With up to 1,000 points, there are about 500,000 possible edges.** Kruskal would build and sort all of them. Prim without a heap never builds them at all:

1. For each point not yet in the tree, keep the cheapest connection to the tree so far.
2. Each round, add the point with the cheapest connection.
3. Then update every remaining point's cheapest connection, using the newly added point.

```python
--8<-- "dsa/worked/l25_1.py:lc1584"
```

**Cost.** There are n rounds of O(n) work. So **O(n²)** time and O(n) memory. That is the best possible for a complete graph, because just looking at every edge once takes that
long.

Kruskal over all the edges is also accepted, at O(n² log n).

The tests compare the function with NetworkX's minimum spanning tree over all pairs of points.

## Mistakes people make

1. **Treating a minimum spanning tree as if it gave shortest routes between nodes.** This is the most common mistake in understanding. It makes the *total* as small as possible,
   not any particular route.
2. **In Prim, using a path length as the priority instead of the single attaching edge.** That changes it into Dijkstra, and gives the wrong tree.
3. **Forgetting to skip edges whose ends are already connected.** It creates cycles in Kruskal.
4. **A graph that is not connected.** It has no spanning tree at all. Check that n − 1 edges were taken.

## Practice

--8<-- "practice-25.1.md"

## Check yourself

??? question "How many edges does a spanning tree of n nodes have, and why?"
    n − 1. Each edge added without making a cycle merges two components. Going from n components to one takes n − 1 merges.

??? question "What's the difference between the priorities in Prim and Dijkstra?"
    Prim uses the cost of the single edge that would attach a node to the tree. Dijkstra uses the length of the whole route from the start.

??? question "Why does a cheapest network never contain a cycle?"
    Removing the most expensive edge of a cycle keeps everything connected, and lowers the cost.

## Follow-ups interviewers ask

??? question "Prim or Kruskal for a complete graph of points?"
    Prim without a heap, O(V²), because there are about V² edges anyway. Kruskal would have to sort all V² edges.

??? question "Is the minimum spanning tree unique?"
    It is if all edge weights are different. With equal weights, there can be several, all with the same total.

??? question "Is the path between two nodes in the MST the shortest path between them?"
    No. The MST makes the total weight of all edges together as small as possible, not the distance between any particular pair.
<div class="done-box" data-lesson="25.1"></div>
