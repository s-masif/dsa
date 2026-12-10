# 17.3 Tree recursion patterns

*Core · about 80 minutes · builds on [14.1](../recursion/recursion.md), [17.1](binary-trees.md)*

Tree problems come in great variety: heights and diameters, paths and sums, symmetry and balance, ancestors and subtrees. It
would be hopeless to memorise a solution for each. Fortunately you don't have to. Nearly every recursive tree solution has one of
three shapes, and once you can recognise which shape a problem needs, the code almost writes itself.

The first shape passes answers *up* from the children to the parent. The second passes information *down* from the root towards
the leaves. The third does both at once in a particular way: it returns one value to the parent while recording a different value as
the answer. That third shape is where most of the hard tree problems live, and mixing up its two values is the most common tree bug
there is. This lesson takes the shapes one at a time, then works through problems that use each.

## Shape 1: return a value up (postorder)

Ask yourself: *if my children already knew their answer, could I work out mine?* If yes, recurse into both children first, then
combine their answers. That's postorder, because the node does its work after its children. The height of a tree is the classic
example: a tree's height is one more than the taller of its two subtrees.

```python
--8<-- "dsa/u17_trees.py:height"
```

The same shape computes a tree's size, its sum, whether it's symmetric, whether two trees are the same, and mirror images. It's
the most common shape by far, and it's the one to try first.

## Shape 2: pass information down (preorder)

Some questions depend on what lies *above* a node: the sum of the values on the path from the root, the largest value seen so far
on the way down, the range of values allowed by the ancestors in a search tree. A node can't work that out from its children. So
pass it down as a parameter, updating it at each step. That's preorder, because a node uses the information before handing it on.

```python
--8<-- "dsa/u17_trees.py:path-sum"
```

Note the leaf test. A path in this problem must end at a *leaf*, a node with no children, so reaching an empty child doesn't count as
the end of a path. If the function returned "target reached" at every `None`, a node with only one child would wrongly end a path at
its missing side.

## Shape 3: return one thing, record another

Here's a question the first shape can't quite answer: what's the longest path between *any* two nodes, the tree's *diameter*?
At each node, the longest path that *bends* there goes down the deepest branch on the left and down the deepest branch on the right.
But that bending path is no use to the parent. A path can pass through a node only once, so a parent can only extend a path that
comes up through *one* of this node's branches.

So the function has to deal with two different quantities. It *returns* the depth of the deeper branch, which is what the parent can
use. And it *records*, in a separate variable, the best bending path seen anywhere, which is the answer.

```python
--8<-- "dsa/u17_trees.py:diameter"
```

The same split, "return what the parent can extend, record what's best here", solves the maximum path sum (below), the longest path
of equal values, and many others. When a tree solution gives wrong answers, check first whether you're returning the bending value by
mistake.

### Returning a flag inside the value

Sometimes you need two answers from a subtree, such as its height *and* whether it's balanced. A neat trick is to return a special
value, here −1, for "unbalanced", which every caller passes straight up.

```python
--8<-- "dsa/u17_trees.py:balanced"
```

The obvious alternative, checking `abs(height(left) − height(right))` at every node with a separate height function, recomputes
heights over and over and costs O(n²) on a tree shaped like a chain. Computing both together keeps it O(n).

## Lowest common ancestor

The *lowest common ancestor* of two nodes p and q is the deepest node that has both of them below it (a node counts as being below
itself). It's a famous question and a good test of the first shape. Each call reports whether it found p or q in its subtree, by
returning that node or `None`. The first node where *both* sides report something is the answer, and it passes itself upwards.

```python
--8<-- "dsa/u17_trees.py:lca"
```

If the current node is p or q itself, it returns itself without looking further. That's correct even when the other node is below it,
because then the current node *is* the lowest common ancestor. All the functions in this part of the lesson are tested on 800 random
trees against simple brute-force checks.

## Choosing the shape

Ask one question: what does the answer at a node depend on? If it depends on answers from the children, return values up. If it
depends on what lies on the path from the root, pass information down. If the overall answer is a best value over all nodes, built
from values the children return, return one thing and record another. Some problems use two shapes together, such as passing a
running maximum down and adding counts back up, as in Count Good Nodes below.

## Spotting it in a problem

"**Height**", "**depth**", "**size**", "**balanced**", "**same**", "**symmetric**", "**mirror**": return up. "**Path from the root**",
"**sum along the path**", "**largest value so far on the path**", "**ancestors**": pass down. "**Longest path between any two
nodes**", "**maximum path sum**", "**diameter**": return one thing, record another. "**Lowest common ancestor**" is its own small
pattern built on returning up.

## Worked problems

### LeetCode 104, 112, 543, 110 and 236 · the shapes on their own

These five are the lesson's code, one per idea. Maximum Depth (104) is `height`. Path Sum (112) is `has_path_sum`, passing the remaining
target down. Diameter of Binary Tree (543) and Balanced Binary Tree (110) are the "return one, record another" and "flag inside the value"
versions above. Lowest Common Ancestor of a Binary Tree (236) is `lowest_common_ancestor`. The tests check each against a brute force: all
root-to-leaf paths for 104 and 112, depths computed separately at every node for 543 and 110, and comparing the two root-to-node paths for
236.

### LeetCode 101 · Symmetric Tree (Easy)

Decide whether a tree is a mirror image of itself around its centre. `[1,2,2,3,4,4,3]` is symmetric; `[1,2,2,null,3,null,3]` is not.

A tree is symmetric when its left and right subtrees are mirrors of each other, which is a question about *two* trees, so write a helper
that takes two nodes. Two trees mirror each other when their roots have equal values, the left tree's *outer* child mirrors the right tree's
outer child (left's left with right's right), and the *inner* children mirror each other (left's right with right's left). Empty trees
mirror each other; an empty tree and a non-empty one don't.

```python
--8<-- "dsa/worked/l17_3.py:lc101"
```

This is Same Tree from lesson 17.1 with the children crossed over, a nice example of how the "walk two trees together" pattern adapts. O(n)
time and O(h) memory. The tests compare it with checking, level by level, that each row of values (including gaps) reads the same backwards.

### LeetCode 1448 · Count Good Nodes in Binary Tree (Medium)

A node is *good* if no node on the path from the root down to it has a greater value. Count the good nodes.

Whether a node is good depends on its ancestors, so this is the "pass down" shape. Pass down the largest value seen on the path so far. A
node is good if its value is at least that maximum; then update the maximum and pass it on to both children. The counts come back *up* and
are added together, so the solution uses both directions at once: information down, totals up.

```python
--8<-- "dsa/worked/l17_3.py:lc1448"
```

Each node is visited once, so O(n) time and O(h) memory. Updating `highest` before the recursive calls is what makes each child see the
maximum *including* its parent. The root is always good, because the path to it contains only itself; starting `highest` at the root's value
makes that automatic. The tests compare it with checking every root-to-leaf path directly.

### LeetCode 124 · Binary Tree Maximum Path Sum (Hard)

A *path* is any sequence of nodes connected by edges, with no node used twice; it doesn't have to pass through the root, and it can bend at
one node. Values can be negative. Return the largest sum of any path. For `[-10,9,20,null,null,15,7]` the answer is 42, the path 15 → 20 → 7.

This is the diameter problem with values instead of lengths, and it's the purest example of the third shape. The helper `gain(node)`
returns the best sum of a path that starts at `node` and goes *down one side*, because that's the only kind of path the parent can extend.
At the same node, the best path that *bends* here takes the node's value plus the best gain on each side, and that gets recorded in `best`.

Negative values add one twist. A branch whose best gain is negative only makes things worse, so we treat it as 0, which means "don't go down
that side at all". That's what `max(gain(child), 0)` does.

```python
--8<-- "dsa/worked/l17_3.py:lc124"
```

`best` starts at the root's value, not 0, because a path must contain at least one node; if every value is negative, the answer is the least
negative single value. O(n) time and O(h) memory. The tests compare it with a brute force that tries every pair of end nodes, finds the path
between them through their lowest common ancestor, and adds it up.

### LeetCode 105 · Construct Binary Tree from Preorder and Inorder Traversal (Medium)

Given the preorder and inorder traversals of a tree with distinct values, rebuild the tree.

Look at what each traversal tells you. Preorder starts with the root. Inorder puts the root *between* its left subtree and its right subtree.
So find the root's value in the inorder list: everything to its left forms the left subtree, everything to its right the right subtree. Then
do the same recursively for each side. And in preorder, after the root, come all the left subtree's roots in preorder, then all the right
subtree's, so taking roots from the preorder list one at a time, building the left subtree before the right, hands each call exactly the root
it needs.

```python
--8<-- "dsa/worked/l17_3.py:lc105"
```

Two details make it O(n). A dictionary from value to inorder position replaces a linear search for the root in every call. And instead of
slicing lists, which copies them, each call works on a range `[lo, hi)` of the inorder list and takes the next root from a shared iterator.
The textbook version that slices the lists is O(n²) in the worst case, and it's what our tests use as the independent check, on random trees
with distinct values.

## Mistakes people make

Returning the bending path to the parent, instead of the one-sided path, is the classic shape-3 bug. Treating a missing child as a leaf ends
paths early in "root-to-leaf" problems. Checking balance with a separate height call at every node costs O(n²). Starting a "best" at 0 when
all values might be negative reports a path that doesn't exist. And in Construct Binary Tree, building the right subtree before the left takes
the wrong roots from the preorder list.

## Practice

--8<-- "practice-17.3.md"

## Check yourself

??? question "In `diameter`, why does `depth` return `1 + max(left, right)` instead of `left + right`?"
    The parent can extend a path through only one of this node's branches. `left + right` is a path that bends here and can't be extended
    upwards.

??? question "In Maximum Path Sum, why is a negative gain replaced by 0?"
    A branch with a negative best sum only lowers any path that includes it, so the best choice is to leave it out, which adds 0.

??? question "Which shape does Count Good Nodes use?"
    Both: the running maximum is passed down, and the counts are added up on the way back.

## Follow-ups interviewers ask

??? question "Your diameter solution returns height but records the diameter on the side. Why both?"
    The parent needs a height to compute its own values, but the diameter through a node combines both children's heights, which can't be passed up as a
    single path. So one value is returned and the other is a running best.

??? question "Lowest Common Ancestor when one of the nodes might not be in the tree?"
    The usual solution assumes both exist. Track whether each target was actually found during the walk, and return None if either is missing.

??? question "How would you find the LCA with parent pointers?"
    Walk up from one node, putting its ancestors in a set, then walk up from the other until you hit one in the set. Or equalise depths and step both up
    together, O(height) and O(1) memory.
<div class="done-box" data-lesson="17.3"></div>
