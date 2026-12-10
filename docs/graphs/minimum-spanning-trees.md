# 25.1 Minimum spanning trees

*Core · about 45 minutes · builds on [19.1](../trees/heaps.md), [23.1](union-find.md), [24.1](dijkstra.md)*

Suppose you have to connect a set of houses to a network, and for every pair of houses you know the cost of running a cable between them.
You don't need a direct cable between every pair; you only need every house to be connected to every other one *somehow*, through any
chain of cables. What's the cheapest set of cables that does it?

The answer is always a tree. If your cables contained a cycle, you could remove the most expensive cable on the cycle and everything would
still be connected, more cheaply. So the cheapest network connecting all n houses uses exactly n − 1 cables and has no cycles: a *spanning
tree*, of minimum total cost. This lesson presents the two classic ways to find one, Kruskal's algorithm and Prim's algorithm, and the
single idea, the *cut property*, that explains why both are right.

## Kruskal: cheapest edges first, skipping cycles

Sort all the edges from cheapest to most expensive. Go through them in that order, and take each edge unless its two ends are already
connected by the edges you've taken. Union-Find (lesson 23.1) answers "already connected?" in nearly O(1), and its `union` method returns
`False` exactly when an edge would close a cycle.

```python
--8<-- "dsa/u21_graphs.py:kruskal"
```

Sorting dominates, so the cost is **O(E log E)**. The loop stops early once it has taken n − 1 edges, because a spanning tree can't have more.

## Why the greedy choice is safe: the cut property

Kruskal takes the cheapest available edge without looking ahead. Why can't that go wrong? The argument is short and worth knowing.

Split the nodes into any two groups. That split is called a *cut*. Any spanning tree must contain at least one edge crossing between the two
groups, otherwise the groups wouldn't be connected. Now take a minimum spanning tree that does *not* contain the cheapest crossing edge e. Add e
to it: that creates a cycle, and the cycle must cross the cut a second time, through some other edge f. Remove f. The result is still a spanning
tree, and since e is no more expensive than f, it costs no more. So there's always a minimum spanning tree that contains the cheapest edge across
any cut.

Each edge Kruskal accepts is the cheapest edge joining two groups that aren't yet connected, which is the cheapest edge across the cut that
separates one of those groups from everything else. So every edge it takes is safe. The tests check both algorithms against a brute force that
tries every set of n − 1 edges on small random connected graphs, and against NetworkX's own minimum spanning tree.

## Prim: grow one tree from a starting node

Prim's algorithm builds the tree outwards from one node. At each step, it adds the cheapest edge that connects a node *inside* the tree to a node
*outside* it. By the cut property (with the cut being "the tree so far" versus "everything else"), that edge is always safe.

The code looks very like Dijkstra's algorithm, with one difference that's easy to miss: the priority of a node is the cost of the *single edge*
that would attach it to the tree, not the length of a whole path from the start.

```python
--8<-- "dsa/u21_graphs.py:prim"
```

With a heap, it's also **O(E log E)**. Prim suits *dense* graphs, where nearly every pair of nodes has an edge, such as points on a plane where
any two points can be joined. There, building and sorting every edge for Kruskal is heavy, and a version of Prim without a heap runs in O(V²), which
is as good as it gets when E is close to V². The worked problem below uses that version.

## The kinds of spanning-tree problems

**Cheapest way to connect everything.** Houses and cables, cities and roads, points on a plane. The plain minimum spanning tree.

**Connect everything, starting from some fixed connections.** Some cables already exist for free. Union them first, then run Kruskal on the rest.

**Optional "wells" or "power stations".** If each node can either be connected to the network or have its own supply at some cost, add a pretend
node standing for "own supply", joined to each real node by an edge with that cost, and find the spanning tree of the bigger graph.

**Which edges are critical?** An edge is in *every* minimum spanning tree if removing it makes the total more expensive, and in *some* if forcing it in
doesn't. Both can be tested by running Kruskal with the edge removed or forced.

## Spotting it in a problem

Look for "**connect all**", "**minimum cost to connect**", "**cheapest network**", "**every pair can be joined at cost …**", with an undirected graph
and no requirement about distances between particular nodes. If the question is about the shortest route between two nodes, it's a shortest-path
problem instead; a minimum spanning tree doesn't give shortest routes.

## Worked problems

### LeetCode 1584 · Min Cost to Connect All Points (Medium)

You get points on a plane. The cost of connecting two points is the *Manhattan distance* between them, |x₁ − x₂| + |y₁ − y₂|. Return the minimum cost
to connect all the points, so that there's exactly one route between any two.

"Exactly one route between any two" is another way of saying "a tree", so this is a minimum spanning tree over the complete graph of the points. With
up to 1,000 points there are about 500,000 possible edges. Kruskal would build and sort all of them; Prim without a heap never builds them at all. It
keeps, for each point not yet in the tree, the cheapest connection to the tree so far. Each round, it adds the point with the cheapest connection, then
updates every remaining point's cheapest connection using the newly added point.

```python
--8<-- "dsa/worked/l25_1.py:lc1584"
```

There are n rounds of O(n) work, so **O(n²)** time and O(n) memory, which is the best possible for a complete graph, because just looking at every edge
once takes that long. Kruskal over all the edges is also accepted, at O(n² log n). The tests compare the function with NetworkX's minimum spanning tree
over all pairs of points.

## Mistakes people make

Treating a minimum spanning tree as if it gave shortest routes between nodes is the most common conceptual mistake: it minimises the *total*, not any
particular route. In Prim, using a path length as the priority instead of the single attaching edge turns it into Dijkstra and gives the wrong tree.
Forgetting to skip edges whose ends are already connected creates cycles in Kruskal. And on a graph that isn't connected there is no spanning tree at
all; check that n − 1 edges were taken.

## Practice

--8<-- "practice-25.1.md"

## Check yourself

??? question "How many edges does a spanning tree of n nodes have, and why?"
    n − 1: each edge added without creating a cycle merges two components, and going from n components to one takes n − 1 merges.

??? question "What's the difference between the priorities in Prim and Dijkstra?"
    Prim uses the cost of the single edge that would attach a node to the tree. Dijkstra uses the length of the whole route from the start.

??? question "Why does a cheapest network never contain a cycle?"
    Removing the most expensive edge of a cycle keeps everything connected and lowers the cost.

## Follow-ups interviewers ask

??? question "Prim or Kruskal for a complete graph of points?"
    Prim without a heap, O(V²), because there are about V² edges anyway. Kruskal would have to sort all V² edges.

??? question "Is the minimum spanning tree unique?"
    It is if all edge weights are different. With equal weights there can be several, all with the same total.

??? question "Is the path between two nodes in the MST the shortest path between them?"
    No. The MST minimises the total weight of all edges together, not the distance between any particular pair.
<div class="done-box" data-lesson="25.1"></div>
