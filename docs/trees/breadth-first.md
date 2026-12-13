# 17.2 Breadth-first traversal

*Core · about 50 minutes · builds on [10.2](../core/queues.md), [17.1](binary-trees.md)*

The traversals of lesson 17.1 dive deep: down the left side to the bottom, back up, then down the next branch. That is the correct order for many problems, but
not for questions about *levels*:

- "What are the values on each row of the tree?"
- "What would you see if you looked at the tree from the right?"
- "How far is the nearest leaf from the root?"

For these, you want to visit the tree in the way that you read a page: the whole first row, then the whole second row, and so on. That is *breadth-first*
traversal. The tool that makes it work is the queue from lesson 10.2.

This lesson has only one new idea, but it is an important one. The same queue-based search, moved from trees to graphs, is how you find shortest paths in lesson
21.2.

## The idea: a queue of discovered nodes

1. Put the root in a queue.
2. Repeat: take the oldest node out of the front, record it, and add its children to the back.

**Why this gives level order:**

- Nodes leave in the order in which they were discovered.
- Children are always discovered after their parents.
- So everything at depth d leaves the queue before anything at depth d + 1. The nodes come out level by level, automatically.

**Many problems want the levels as separate groups,** not one long list. One observation makes this easy: at the moment when a level begins, the queue holds *exactly* that level's
nodes, and nothing else. So:

1. Note the queue's length.
2. Take out exactly that many nodes.
3. The children that they add form the next level.

```python
--8<-- "dsa/u17_trees.py:bfs"
```

**`range(len(queue))` is calculated once,** before the inner loop starts. So the children added during the loop do not get mixed into the current level.

**Cost.** Every node enters and leaves the queue once, so the time is **O(n)**. The memory is the size of the widest level. For a full tree, that is about n/2: the bottom row.

### Breadth-first or depth-first?

Both visit every node in O(n) time. So the choice depends on what the question needs:

| | Breadth-first | Depth-first |
| --- | --- | --- |
| natural fit | anything about levels, or distance from the root. It can stop as soon as it finds what it is looking for at the shallowest depth. | anything about paths from the root, or answers built from the children up |
| memory | one level: up to O(n) for a wide tree | one path: O(h) |
| uses less memory on | a tall, thin tree | a short, bushy tree |

## The kinds of level problems

**Collect the levels.** Level-order traversal itself; bottom-up level order (reverse at the end); zigzag order (reverse every other level).

**Summarise each level.** The average, the maximum, the sum, the number of nodes, or the first or last node of each level. The right side view is "the last node of each level". Do
something with each group as you finish it.

**Find the shallowest something.** The minimum depth, the nearest leaf, the first level that satisfies a condition. Breadth-first can stop as soon as it finds the first one,
because nothing shallower is left to look at.

**Connect nodes on the same level.** Some problems link each node to its right neighbour on the same level. They process each level as a group, and link neighbours as they come
out of the queue.

## Spotting it in a problem

The words to look for are "**level**", "**row**", "**depth**", "**layer**", "**right side view**", "**zigzag**", "**minimum depth**" or "**nearest**".

If the question is about distances from the root, or wants to stop at the shallowest answer, breadth-first is the natural choice.

## Worked problems

### LeetCode 102 · Binary Tree Level Order Traversal (Medium)

Return the values of the tree level by level, as a list of lists. This is the lesson's code. In an interview, say two things:

1. **Why a queue gives level order:** nodes leave in the order in which they were discovered, so a whole level leaves before the next.
2. **How the levels are separated:** the queue holds exactly one level when that level starts.

The tests check it against an independent method. That method records each node's depth during a depth-first walk, and groups the values by depth.

### LeetCode 637 · Average of Levels in Binary Tree (Easy)

Return the average value of the nodes on each level.

This is "summarise each level":

1. Process one level at a time.
2. Add up its values.
3. Divide by the number of nodes in it, which is the queue's length when the level started.

```python
--8<-- "dsa/worked/l17_2.py:lc637"
```

**Cost.** O(n) time, with memory for the widest level.

LeetCode accepts answers within 10⁻⁵, and Python's division is exact enough.

**One thing worth noticing:** node values can be as large as 2³¹ − 1. So in languages with fixed-size integers, adding up a level can overflow. Python's integers do not have that
problem.

The tests compare the averages with those calculated from the depth-first grouping.

### LeetCode 199 · Binary Tree Right Side View (Medium)

Imagine that you stand to the right of the tree. Return the values that you can see, from top to bottom. For `[1,2,3,null,5,null,4]`, the answer is `[1,3,4]`.

**You see exactly one node on each level:** the rightmost one. In a level-by-level traversal that adds children left before right, the rightmost node of a level is the *last* one in
the queue when that level begins. So record `queue[-1]` at the start of each level, then process the level as usual.

```python
--8<-- "dsa/worked/l17_2.py:lc199"
```

**Cost.** O(n) time.

**A common mistake** is to think that the answer is "keep going right from the root". That fails whenever a deeper level only has nodes in the left subtree. In `[1,2,3,4]`, the 4 is
under the 2. But it is visible from the right, because nothing on its level is further right.

**A depth-first version also works:** visit the right child before the left, and record the first node seen at each new depth.

The tests compare with the last value of each level from the depth-first grouping.

### LeetCode 103 · Binary Tree Zigzag Level Order Traversal (Medium)

Return the levels, but change direction each time: the first level left to right, the second right to left, and so on.

**It is tempting to change the order in which children are added to the queue.** But that is difficult and easy to get wrong, because reversing the order of one level also changes
how its children come out.

**The simple way:** do an ordinary level-order traversal, and reverse every second level's list before you save it. Reversing a list of k values costs O(k). So the total is still
O(n).

```python
--8<-- "dsa/worked/l17_2.py:lc103"
```

If you want to avoid the reversal, you can build each level in a deque: append to the right on left-to-right levels, and to the left on right-to-left levels. The cost is the same.
Choose whichever you can explain more clearly.

### LeetCode 111 · Minimum Depth of Binary Tree (Easy)

Return the number of nodes on the shortest path from the root down to a *leaf*: a node with no children.

This is the "shallowest something" kind, and breadth-first fits it perfectly:

1. Walk the tree level by level, and count levels.
2. Return as soon as you take a leaf out of the queue.

Every node on a shallower level has already been seen. So that leaf is the nearest one.

```python
--8<-- "dsa/worked/l17_2.py:lc111"
```

**Cost.** In the worst case, this is O(n). But on a lopsided tree with a leaf near the top, it stops long before it sees the whole tree.

**The trap in the depth-first version is a node with only one child.** Taking the minimum of both children's depths would count the missing child as depth 0. It would then report a
path to a node that is not a leaf.

The independent check in our tests is exactly that careful depth-first version, which only recurses into children that exist.

## Mistakes people make

1. **Using a list with `pop(0)` instead of a deque.** Every removal becomes O(n).
2. **Calculating `len(queue)` again inside the loop condition.** It mixes levels together.
3. **Adding `None` children to the queue, and then reading `.val` from them.** It crashes.
4. **In minimum-depth problems, treating a node with one child as a leaf.** The answer is too small.

## Practice

--8<-- "practice-17.2.md"

## Check yourself

??? question "Why does breadth-first search find the minimum depth faster than depth-first search on a very unbalanced tree?"
    Breadth-first stops at the first leaf that it meets, which is on the shallowest level. Depth-first may explore a long, deep branch first.

??? question "Why does the queue hold exactly one level when a new level starts?"
    The previous level's nodes have all been taken out. The only nodes added while they were processed are their children, and those form the next level.

??? question "What memory does breadth-first traversal need for a perfect binary tree of 15 nodes?"
    Room for the widest level: the bottom row of 8 nodes.

## Follow-ups interviewers ask

??? question "How do you know where one level ends in BFS?"
    Read the queue's length at the start of each level, and process exactly that many nodes. Anything added during that loop belongs to the next level.

??? question "Right Side View with DFS instead of BFS?"
    Visit the right child before the left, and record the first node that you see at each depth. O(n) time, O(height) memory.

??? question "When is BFS's memory worse than DFS's?"
    BFS holds a whole level, up to about n/2 nodes in a full tree. DFS holds one path: the height. For wide, shallow trees, DFS uses less. For very deep, thin trees, BFS
    uses less.
<div class="done-box" data-lesson="17.2"></div>
