# 24.2 0-1 BFS

*Core · about 40 minutes · builds on [10.2](../core/queues.md), [21.2](bfs-dfs.md), [24.1](dijkstra.md)*

Two algorithms find shortest paths so far:

- **Breadth-first search** handles graphs where every edge costs the same.
- **Dijkstra's algorithm** handles any non-negative costs, at the price of a heap and an extra log factor.

Between them is a surprisingly common special case: **every edge costs either 0 or 1.** Some moves are free, and others cost one unit. Examples:

- following a road sign is free, but changing it costs one;
- walking through an empty cell is free, but breaking through a wall costs one.

For this case, there is a neat algorithm that runs in O(V + E), as fast as BFS, using only a deque. It is called *0-1 BFS*. Understanding why it works is a good way to understand both
BFS and Dijkstra better.

## The idea: a deque instead of a heap

Dijkstra uses a heap to find the closest unsettled node. Think about which distances can be waiting in that heap when every weight is 0 or 1.

If the node being processed has distance d, then every node waiting has distance d or d + 1:

- anything smaller would have been processed already;
- nothing reachable so far can be more than one step more expensive.

**With only two possible values, you do not need a heap to keep them in order. A deque does it:**

- A node reached by a free edge has the *same* distance d as the current node. So it goes to the *front* of the deque.
- A node reached by a cost-1 edge has distance d + 1. So it goes to the *back*.

The deque then always holds all the d's before all the d + 1's. That is exactly the order in which Dijkstra would process them.

```python
--8<-- "dsa/u21_graphs.py:zero-one"
```

**Cost.** Each node can be added more than once, if its distance improves. But that happens at most a constant number of times for each incoming edge. So the total cost is **O(V + E)**,
instead of O(E log V).

The tests compare it with Floyd–Warshall and with NetworkX, on random 0/1-weighted graphs.

**Pushes and pops.** Like Dijkstra with lazy deletion, the code only pushes a node when its distance actually improves. That keeps the number of pushes small. A node may be popped more than
once, if its distance improved after it was first pushed. Processing it again does no harm: it just relaxes its edges again, with its current, best distance.

## The kinds of 0-1 problems

**Free moves and paid moves on a grid.**

- Moving in the direction that an arrow points is free; any other direction costs one change.
- Moving onto an empty cell is free; moving onto an obstacle costs one removal.

Both worked problems below are this kind.

**The smallest number of changes or removals.** Whenever the question is "the minimum number of things to change, break, flip or remove so that a path exists", model each change as a cost-1
edge, and everything else as a cost-0 edge.

**Layered states.** Some problems have states like (position, whether you have used your one special move). Moves within a layer may be free, and moves between layers may cost one, or the
other way round. The same deque method applies.

**Small weights above 1.** If the weights are small whole numbers, but more than 0 and 1, the same idea extends to a list of buckets, one for each distance ("Dial's algorithm"). But at that
point, Dijkstra with a heap is usually simpler and fast enough.

## Spotting it in a problem

Look for "**minimum number of**" changes, removals, flips or walls, on a grid or graph where most moves are free. Then choose:

| Costs of the moves | Algorithm |
| --- | --- |
| every move costs the same | plain BFS |
| any non-negative numbers | Dijkstra |
| only 0 and 1 | the deque (0-1 BFS) |

## Worked problems

### LeetCode 2290 · Minimum Obstacle Removal to Reach Corner (Hard)

A grid has empty cells (0) and obstacles (1). You can move up, down, left or right, and you can remove obstacles. What is the smallest number of obstacles that you must remove to get from
the top-left corner to the bottom-right one? Both corners are empty.

- Moving onto an empty cell costs nothing.
- Moving onto an obstacle costs one removal.

So the weight of a move is just the value of the cell that you move onto, 0 or 1. The answer is the shortest distance from corner to corner. That is 0-1 BFS on the grid, with neighbours
calculated from coordinates as usual.

```python
--8<-- "dsa/worked/l24_2.py:lc2290"
```

**Cost.** With up to 10⁵ cells, the O(rows × cols) cost of 0-1 BFS matters. Dijkstra would also pass, but with a heap and a log factor.

The tests compare it with NetworkX's Dijkstra on the same grid graph.

### LeetCode 1368 · Minimum Cost to Make at Least One Valid Path in a Grid (Hard)

Each cell of a grid holds a sign: 1 means "go right", 2 "go left", 3 "go down", 4 "go up". You start at the top-left, and follow the signs. You can change the sign in any cell, at a cost of 1
for each change. What is the least total cost to make the signs lead from the top-left to the bottom-right?

**This is a hidden 0-1 graph.** From each cell, there are four possible moves:

- The move in the direction that its sign points costs 0, because you follow the sign.
- Each of the other three costs 1, because you would have to change the sign to go that way.

Changing a cell's sign more than once never helps, because a good path visits each cell at most once. So the cost of a route really is the number of signs that it disagrees with. The cheapest
route is a 0-1 shortest path.

```python
--8<-- "dsa/worked/l24_2.py:lc1368"
```

**The line `(dq.appendleft if w == 0 else dq.append)((nr, nc))`** chooses which end of the deque to use, in one expression.

**Cost.** O(rows × cols), for four moves for each cell.

The tests compare it with NetworkX's Dijkstra on the grid, with the same 0/1 weights.

## Mistakes people make

1. **Putting every node at the back of the deque.** That changes 0-1 BFS into plain BFS, and gives wrong distances.
2. **Marking nodes as visited when they are first pushed,** as plain BFS does. That can lock in a cost-1 distance before a cost-0 route is found. Only update a node when its distance actually
   improves.
3. **Using 0-1 BFS when some weight is 2 or more.** It gives wrong answers.
4. **In grid problems, putting the cost on the wrong cell** (the one you leave instead of the one you enter, or the other way round). That changes the answer. So decide what each move costs
   before you write the loop.

## Practice

--8<-- "practice-24.2.md"

## Check yourself

??? question "Why can a deque replace Dijkstra's heap when weights are only 0 or 1?"
    While a node at distance d is processed, every waiting node has distance d or d + 1. Free moves go to the front, and cost-1 moves to the back. So the deque stays in
    distance order.

??? question "In Minimum Cost to Make a Valid Path, which moves cost 0?"
    Only the move in the direction that the current cell's sign points. The other three directions each cost one sign change.

## Follow-ups interviewers ask

??? question "Why can't plain BFS handle 0-cost edges?"
    BFS assumes that each step adds the same cost. A 0-cost edge reaches a node with the same distance. Plain BFS would put it at the back, and treat it as further away.

??? question "What if edge weights are 0, 1 or 2?"
    0-1 BFS does not apply directly. Use Dijkstra, or split each weight-2 edge into two weight-1 edges with a middle node.

??? question "Can a node be taken from the deque more than once?"
    It can be added more than once, with different distances. So skip it when the popped distance is larger than its best known distance, as in Dijkstra.
<div class="done-box" data-lesson="24.2"></div>
