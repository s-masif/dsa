# 17.3 Tree recursion patterns

*Core · about 80 minutes · builds on [14.1](../recursion/recursion.md), [17.1](binary-trees.md)*

Tree problems come in great variety: heights and diameters, paths and sums, symmetry and balance, ancestors and subtrees. It would be hopeless to memorise a
solution for each. Fortunately, you do not have to. Nearly every recursive tree solution has one of three shapes. When you can recognise which shape a problem
needs, the code almost writes itself.

| Shape | Direction | Order |
| --- | --- | --- |
| 1 | passes answers *up*, from the children to the parent | postorder |
| 2 | passes information *down*, from the root towards the leaves | preorder |
| 3 | does both at once, in a particular way: it *returns* one value to the parent, while it *records* a different value as the answer | postorder |

The third shape is where most of the hard tree problems are. Mixing up its two values is the most common tree bug there is.

This lesson takes the shapes one at a time. Then it works through problems that use each.

## Shape 1: return a value up (postorder)

Ask yourself: *if my children already knew their answer, could I calculate mine?* If yes:

1. recurse into both children first;
2. then combine their answers.

That is postorder, because the node does its work after its children.

The height of a tree is the classic example: a tree's height is one more than the height of the taller of its two subtrees.

```python
--8<-- "dsa/u17_trees.py:height"
```

The same shape calculates a tree's size, its sum, whether it is symmetric, whether two trees are the same, and mirror images. It is by far the most common shape, and it is the one
to try first.

## Shape 2: pass information down (preorder)

Some questions depend on what is *above* a node:

- the sum of the values on the path from the root;
- the largest value seen so far on the way down;
- the range of values that the ancestors allow, in a search tree.

A node cannot calculate that from its children. So pass it down as a parameter, and update it at each step. That is preorder, because a node uses the information before it hands
it on.

```python
--8<-- "dsa/u17_trees.py:path-sum"
```

**Note the leaf test.** A path in this problem must end at a *leaf*, a node with no children. So reaching an empty child does not count as the end of a path. If the function
returned "target reached" at every `None`, a node with only one child would wrongly end a path at its missing side.

## Shape 3: return one thing, record another

Here is a question that the first shape cannot quite answer: what is the longest path between *any* two nodes? That is the tree's *diameter*.

- At each node, the longest path that *bends* there goes down the deepest branch on the left, and down the deepest branch on the right.
- But that bending path is no use to the parent. A path can pass through a node only once. So a parent can only extend a path that comes up through *one* of this node's branches.

So the function must deal with two different quantities:

- It ***returns*** the depth of the deeper branch. That is what the parent can use.
- It ***records***, in a separate variable, the best bending path seen anywhere. That is the answer.

```python
--8<-- "dsa/u17_trees.py:diameter"
```

The same split, "return what the parent can extend; record what is best here", solves the maximum path sum (below), the longest path of equal values, and many others.

When a tree solution gives wrong answers, first check whether you return the bending value by mistake.

### Returning a flag inside the value

Sometimes you need two answers from a subtree, such as its height *and* whether it is balanced. A neat method is to return a special value, here −1, for "unbalanced". Every caller
passes it directly up.

```python
--8<-- "dsa/u17_trees.py:balanced"
```

**The obvious alternative is slower.** It checks `abs(height(left) − height(right))` at every node, with a separate height function. That calculates heights again and again:

- If it checks every node without stopping at the first failure, it costs O(n²) on a tree shaped like a chain.
- Even with an early stop, it is O(n log n) on a balanced tree.

Calculating both values together keeps it O(n).

## Lowest common ancestor

The *lowest common ancestor* of two nodes p and q is the deepest node that has both of them below it. (A node counts as being below itself.) It is a famous question, and a good test
of the first shape.

1. Each call reports whether it found p or q in its subtree, by returning that node or `None`.
2. The first node where *both* sides report something is the answer.
3. That node passes itself upwards.

```python
--8<-- "dsa/u17_trees.py:lca"
```

**If the current node is p or q itself, it returns itself without looking further.** That is correct even when the other node is below it, because then the current node *is* the
lowest common ancestor.

All the functions in this part of the lesson are tested on 800 random trees, against simple brute-force checks.

## Choosing the shape

Ask one question: *what does the answer at a node depend on?*

| It depends on… | Shape |
| --- | --- |
| answers from the children | return values up |
| what is on the path from the root | pass information down |
| a best value over all nodes, built from values that the children return | return one thing, record another |

Some problems use two shapes together. For example, Count Good Nodes, below, passes a running maximum down, and adds counts back up.

## Spotting it in a problem

| Words in the problem | Shape |
| --- | --- |
| "**height**", "**depth**", "**size**", "**balanced**", "**same**", "**symmetric**", "**mirror**" | return up |
| "**path from the root**", "**sum along the path**", "**largest value so far on the path**", "**ancestors**" | pass down |
| "**longest path between any two nodes**", "**maximum path sum**", "**diameter**" | return one thing, record another |
| "**lowest common ancestor**" | its own small pattern, built on returning up |

## Worked problems

### LeetCode 104, 112, 543, 110 and 236 · the shapes on their own

These five are the lesson's code, one for each idea:

| Problem | Function |
| --- | --- |
| Maximum Depth (104) | `height` |
| Path Sum (112) | `has_path_sum`, which passes the remaining target down |
| Diameter of Binary Tree (543) | the "return one, record another" version above |
| Balanced Binary Tree (110) | the "flag inside the value" version above |
| Lowest Common Ancestor of a Binary Tree (236) | `lowest_common_ancestor` |

The tests check each against a brute force:

- all root-to-leaf paths, for 104 and 112;
- depths calculated separately at every node, for 543 and 110;
- comparing the two root-to-node paths, for 236.

### LeetCode 101 · Symmetric Tree (Easy)

Decide whether a tree is a mirror image of itself around its centre. `[1,2,2,3,4,4,3]` is symmetric; `[1,2,2,null,3,null,3]` is not.

A tree is symmetric when its left and right subtrees are mirrors of each other. That is a question about *two* trees, so write a helper that takes two nodes.

Two trees mirror each other when:

- their roots have equal values;
- the left tree's *outer* child mirrors the right tree's outer child (left's left with right's right);
- the *inner* children mirror each other (left's right with right's left).

Two empty trees mirror each other. An empty tree and a non-empty one do not.

```python
--8<-- "dsa/worked/l17_3.py:lc101"
```

This is Same Tree from lesson 17.1, with the children crossed over. It is a good example of how the "walk two trees together" pattern adapts.

**Cost.** O(n) time and O(h) memory.

The tests compare it with checking, level by level, that each row of values (including gaps) reads the same backwards.

### LeetCode 1448 · Count Good Nodes in Binary Tree (Medium)

A node is *good* if no node on the path from the root down to it has a greater value. Count the good nodes.

Whether a node is good depends on its ancestors. So this is the "pass down" shape:

1. Pass down the largest value seen on the path so far.
2. A node is good if its value is at least that maximum.
3. Then update the maximum, and pass it on to both children.

The counts come back *up* and are added together. So the solution uses both directions at once: information down, totals up.

```python
--8<-- "dsa/worked/l17_3.py:lc1448"
```

**Cost.** Each node is visited once: O(n) time and O(h) memory.

What each important detail does:

- **Updating `highest` before the recursive calls** makes each child see the maximum *including* its parent.
- **Starting `highest` at the root's value** makes the root good automatically. The root is always good, because the path to it contains only itself.

The tests compare it with checking every root-to-leaf path directly.

### LeetCode 124 · Binary Tree Maximum Path Sum (Hard)

A *path* is any sequence of nodes connected by edges, with no node used twice. It does not have to pass through the root, and it can bend at one node. Values can be negative.
Return the largest sum of any path. For `[-10,9,20,null,null,15,7]`, the answer is 42: the path 15 → 20 → 7.

This is the diameter problem with values instead of lengths. It is the clearest example of the third shape.

- **The helper `gain(node)` returns** the best sum of a path that starts at `node` and goes *down one side*. That is the only kind of path that the parent can extend.
- **At the same node, the best path that *bends* here** takes the node's value plus the best gain on each side. That gets recorded in `best`.

**Negative values add one complication.** A branch whose best gain is negative only makes things worse. So we treat it as 0, which means "do not go down that side at all". That is
what `max(gain(child), 0)` does.

```python
--8<-- "dsa/worked/l17_3.py:lc124"
```

**`best` starts at the root's value, not 0,** because a path must contain at least one node. If every value is negative, the answer is the least negative single value.

**Cost.** O(n) time and O(h) memory.

The tests compare it with a brute force. The brute force tries every pair of end nodes, finds the path between them through their lowest common ancestor, and adds it up.

### LeetCode 105 · Construct Binary Tree from Preorder and Inorder Traversal (Medium)

Given the preorder and inorder traversals of a tree with different values, rebuild the tree.

**Look at what each traversal tells you:**

- Preorder starts with the root.
- Inorder puts the root *between* its left subtree and its right subtree.

**So:**

1. Find the root's value in the inorder list.
2. Everything to its left forms the left subtree. Everything to its right forms the right subtree.
3. Do the same recursively for each side.

**Where each call gets its root.** In preorder, after the root, come all the left subtree's roots in preorder, then all the right subtree's. So take roots from the preorder list one
at a time, and build the left subtree before the right. Then each call gets exactly the root that it needs.

```python
--8<-- "dsa/worked/l17_3.py:lc105"
```

**Two details make it O(n):**

- **A dictionary from value to inorder position** replaces a linear search for the root in every call.
- **Ranges instead of slices.** Slicing lists copies them. So each call works on a range `[lo, hi)` of the inorder list, and takes the next root from a shared iterator.

The textbook version that slices the lists is O(n²) in the worst case. Our tests use it as the independent check, on random trees with different values.

## Mistakes people make

1. **Returning the bending path to the parent,** instead of the one-sided path. That is the classic shape-3 bug.
2. **Treating a missing child as a leaf.** It ends paths early in "root-to-leaf" problems.
3. **Checking balance with a separate height call at every node.** It can cost O(n²).
4. **Starting a "best" at 0 when all values might be negative.** It reports a path that does not exist.
5. **In Construct Binary Tree, building the right subtree before the left.** It takes the wrong roots from the preorder list.

## Practice

--8<-- "practice-17.3.md"

## Check yourself

??? question "In `diameter`, why does `depth` return `1 + max(left, right)` instead of `left + right`?"
    The parent can extend a path through only one of this node's branches. `left + right` is a path that bends here, and it cannot be extended upwards.

??? question "In Maximum Path Sum, why is a negative gain replaced by 0?"
    A branch with a negative best sum only lowers any path that includes it. So the best choice is to leave it out, which adds 0.

??? question "Which shape does Count Good Nodes use?"
    Both. The running maximum is passed down, and the counts are added up on the way back.

## Follow-ups interviewers ask

??? question "Your diameter solution returns height but records the diameter on the side. Why both?"
    The parent needs a height to calculate its own values. But the diameter through a node combines both children's heights, and that cannot be passed up as a single
    path. So one value is returned, and the other is a running best.

??? question "Lowest Common Ancestor when one of the nodes might not be in the tree?"
    The usual solution assumes that both exist. Record whether each target was actually found during the walk, and return None if either is missing.

??? question "How would you find the LCA with parent pointers?"
    Walk up from one node, and put its ancestors in a set. Then walk up from the other until you reach one in the set. Or make the depths equal and step both up
    together: O(height) time and O(1) memory.
<div class="done-box" data-lesson="17.3"></div>
