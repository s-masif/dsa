# 33.2 Binary lifting and lowest common ancestors

*Extended · about 60 minutes · builds on [3.4](../foundations/binary-and-bits.md), [17.3](../trees/tree-recursion.md), [21.2](../graphs/bfs-dfs.md)*

Lesson 17.3 found the lowest common ancestor (LCA) of two nodes in a binary tree with one recursive walk: O(n) for a single question.

Some problems ask thousands of such questions about the same tree. Or they ask for "the ancestor 5,000 levels above this node", again and again. Walking up one parent at a time costs
O(depth) for each question. That is O(n) for a tall, thin tree, and too slow for 10⁴ or 10⁵ questions.

*Binary lifting* fixes this. It calculates in advance, for every node, its ancestors at distances 1, 2, 4, 8, 16, and so on.

- Any distance k is a sum of powers of two (its binary form). So you can climb k levels in at most log₂ k jumps.
- With the same table, the LCA of two nodes also takes O(log n).

## The idea: jumps of 1, 2, 4, 8, ...

Think of climbing a staircase with 13 steps. You could go one step at a time. Or, if you had magic boots for jumps of 8, 4, 2 and 1 steps, you could jump 8, then 4, then 1, because
13 = 8 + 4 + 1 (binary 1101). Three jumps instead of thirteen.

**For a tree, the "boots" are a table `up[j][v]`:** the ancestor 2ʲ levels above v, or −1 if the tree is not that tall.

- The first row is simply the parent.
- Every other row comes from the row before it, with one simple fact: jumping 2ʲ levels is jumping 2ʲ⁻¹ levels twice.

> up[j][v] = up[j − 1][ up[j − 1][v] ]

So the whole table takes O(n log n) time and memory to build, row by row.

Here are the rows for a path of eight nodes, 0 at the top and 7 at the bottom, where each node's parent is the node before it:

<div class="stepper" data-trace="lifting-table"></div>

**To find the k-th ancestor,** look at k in binary. For each 1 bit at position j, jump 2ʲ levels. Stop early if you fall off the top of the tree.

## LCA with the same table

To find the LCA of nodes a and b, you also need each node's depth (from one BFS or DFS from the root). Then:

1. **Level them.** Lift the deeper node until both are at the same depth, using the k-th-ancestor method with k = the depth difference. If they are now the same node, that node is the LCA (one was
   an ancestor of the other).
2. **Climb together.** Try jumps from the largest to the smallest:
    - If jumping 2ʲ from both lands on *different* nodes, the LCA is still above. So make the jump.
    - If it lands on the same node, that node is a common ancestor, but maybe not the lowest. So do not jump.

    After trying every size, a and b are the two children just below the LCA. So the answer is their parent.

**Step 2 is binary search in disguise.** You are finding the highest level where a's and b's ancestors still differ, deciding one bit of the distance at a time, from the largest bit down.

## The kinds of binary-lifting problems

**K-th ancestor queries.** Many "go up k levels" questions on a fixed tree. Kth Ancestor of a Tree Node, below.

**Many LCA queries.** Anything about the path between two nodes:

- its length is depth[a] + depth[b] − 2 × depth[lca];
- if you also keep a running total from the root to each node, the path total is total[a] + total[b] − 2 × total[lca].

Minimum Edge Weight Equilibrium Queries, below.

**One LCA question.** A single recursive walk, as in lesson 17.3, is simpler. Lowest Common Ancestor of Deepest Leaves, below, is an example where the recursive idea is the correct one.

## Spotting it in a problem

**Look for** a **fixed tree** (given as parent pointers or as edges), and **many queries** that each involve going up the tree, or the path between two nodes. Both n and the number of queries are
around 10⁴ to 10⁵.

If there is only one query, or the tree is a balanced binary tree with depth about log n, the simple walk is enough.

## Worked problems

### LeetCode 1483 · Kth Ancestor of a Tree Node (Hard)

A tree with n nodes is given by `parent`, where `parent[0] = -1` is the root. Answer up to 5 × 10⁴ calls `getKthAncestor(node, k)`: the k-th ancestor of node, or −1 if there is not one.

Build the table once. Then answer each call with one jump for each 1 bit of k.

```python
--8<-- "dsa/worked/l33_2.py:lc1483"
```

**Cost.** Building is O(n log n). Each call is O(log k).

**Why it matters.** On a path-shaped tree of 5 × 10⁴ nodes, walking up one parent at a time could cost up to 5 × 10⁴ steps for each call: billions in total. The table answers 5 × 10⁴ calls in a
fraction of a second.

The tests replay the statement's example, and compare with walking up one parent at a time, on random tall, thin trees.

### LeetCode 1123 · Lowest Common Ancestor of Deepest Leaves (Medium)

Return the lowest common ancestor of all the deepest leaves of a binary tree. (If there is only one deepest leaf, that leaf is the answer.)

**There is only one question, so no table is needed.** Each subtree reports two things: its height, and the LCA of its own deepest leaves.

- **The left subtree is taller:** all the deepest leaves are on the left. So pass the left's answer up.
- **The right subtree is taller:** the same, on the right.
- **They are equally tall:** the deepest leaves are on both sides. So this node is the lowest one that joins them.

```python
--8<-- "dsa/worked/l33_2.py:lc1123"
```

**Cost.** One visit for each node: O(n).

The tests replay the statement's three examples. They also compare with listing every root-to-leaf path, and taking the longest common start of the deepest ones.

### LeetCode 2846 · Minimum Edge Weight Equilibrium Queries in a Tree (Hard)

A tree of n nodes has weighted edges, with weights from 1 to 26. For each query (a, b), find the smallest number of edges on the path from a to b whose weights you would have to change, so that every
edge on the path has the same weight. Each query is independent. n ≤ 10⁴, with up to 2 × 10⁴ queries.

**To make all weights equal with the fewest changes,** keep the most common weight, and change the rest. So the answer is (path length) − (count of the most common weight on the path).

**Both come from root-to-node information:**

- `count[v][w]` is the number of edges of weight w from the root to v.
- The path from a to b has count[a][w] + count[b][w] − 2 × count[lca][w] edges of weight w. That is because the part above the LCA is counted in both a's and b's paths, and it is not on the a–b
  path.

```python
--8<-- "dsa/worked/l33_2.py:lc2846"
```

**Cost.**

- BFS from node 0 fills in parents, depths and counts: O(26 n) for copying count lists.
- The lifting table is O(n log n).
- Each query is O(log n) for the LCA, plus 26 for the weights.

The tests replay the statement's examples, and compare with finding each path by BFS and counting weights directly, on random trees.

## Mistakes people make

1. **Making the root's parent −1 in the LCA table.** The LCA code jumps without checking for −1. So it is simpler to make the root its own parent there, as 2846 does. Then jumps past the root just
   stay at the root. (The k-th ancestor code is different: it must report −1, so it keeps −1 and checks for it.)
2. **Too few levels.** You need enough rows for the largest jump: ⌈log₂ n⌉ rows, plus a margin. `n.bit_length()` is a safe choice.
3. **Climbing together from small jumps to large.** It must be from the largest jump down. Going upwards does not find the highest level where the ancestors differ.
4. **Forgetting the "one is an ancestor of the other" case** after levelling. Check `a == b` before the second loop.

## Practice

--8<-- "practice-33.2.md"

## Check yourself

??? question "Which jumps does binary lifting make to climb 22 levels?"
    22 = 16 + 4 + 2 (binary 10110): jumps of 16, 4 and 2 levels.

??? question "Why is up[j][v] = up[j − 1][up[j − 1][v]]?"
    Climbing 2ʲ levels is climbing 2ʲ⁻¹ levels, and then another 2ʲ⁻¹ levels from there.

??? question "After 'climb together', why is the answer the parent of a, and not a itself?"
    The loop only jumps when the landing nodes differ. So a and b end as the highest pair of different ancestors: the two children just below the LCA.

## Follow-ups interviewers ask

??? question "What's the distance between two nodes in a tree?"
    depth[a] + depth[b] − 2 × depth[lca(a, b)].

??? question "Can you answer LCA queries in O(1) each?"
    Yes. Write down the nodes in the order in which a DFS visits them (an Euler tour). Then an LCA becomes a range-minimum query over depths, which a sparse table (lesson 32.1)
    answers in O(1). It is rarely needed in interviews.

??? question "The tree changes between queries. Does binary lifting still work?"
    Adding a new leaf is fine: its row entries come from its parent's, in O(log n). Moving subtrees around breaks the table. That needs heavier structures.

<div class="done-box" data-lesson="33.2"></div>
