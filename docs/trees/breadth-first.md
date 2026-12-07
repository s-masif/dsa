# 17.2 Breadth-first traversal

*Core · about 25 minutes · builds on [17.1](binary-trees.md), [10.2](../core/queues.md)*

**You already know** depth-first traversal and queues.

**After this lesson you'll be able to** visit a tree level by level with a queue, and process each level as a group.

## The problem

Return the values of a tree **level by level**: `[[1], [2, 3], [4, 5, 7]]`. Depth-first orders jump between levels.

## The idea: a queue of discovered nodes

Put the root in a queue. Repeatedly take the oldest node out, record it, and add its children at the back. Nodes
leave in the order they were discovered, which is level by level: everything at depth d is discovered before anything
at depth d + 1.

To group by level, note that **when a level begins, the queue holds exactly that level's nodes**. Process
`len(queue)` nodes, and the children they add form the next level.

```python
--8<-- "dsa/u17_trees.py:bfs"
```

`range(len(queue))` is evaluated once, before the loop starts, so children added during the loop belong to the next
level.

**Time and memory:** O(n) time. Space is the widest level, up to about n/2 for a full tree.

## What level grouping enables

- **Right side view:** the last value of each level.
- **Level averages, maximums, zigzag order:** do something per level.
- **Minimum depth:** the first level that contains a leaf; BFS can stop early, DFS can't.

The same queue-based search is the main tool for shortest paths in unweighted graphs (lesson 21.2).

## Common mistakes

- Using a list with `pop(0)` instead of a deque: O(n) per pop.
- Recomputing `len(queue)` inside the loop condition: levels get mixed.
- Adding `None` children to the queue and then reading `.val` from them.

## Practice

--8<-- "practice-17.2.md"

## Quick check

??? question "Why does BFS find the minimum depth faster than DFS on a very unbalanced tree?"
    BFS stops at the first leaf it meets, which is on the shallowest level; DFS may explore a long deep branch first.

<div class="done-box" data-lesson="17.2"></div>
