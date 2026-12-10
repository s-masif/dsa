# 17.1 Binary trees and depth-first traversal

*Core · about 60 minutes · builds on [10.1](../core/stacks.md), [11.1](../core/linked-lists.md), [14.1](../recursion/recursion.md)*

A linked list is a chain of nodes where each node points to one next node. Let each node point to *two* nodes instead, and you
get a binary tree. That small change gives a structure that can describe family trees, file systems, the layout of a web page,
the moves in a game, and the way a calculator reads an expression. Trees are also the shape behind several fast data structures
you'll meet soon: binary search trees, heaps and tries.

This part of the handbook is about working with trees, and it starts with the most basic skill: visiting every node. There are
several orders to do it in, and choosing the right order is often the key to a tree problem. Since every part of a tree is itself
a tree, most of this code is recursive, and the recursion habits of lesson 14.1 will pay off immediately.

## Nodes with two children

A binary tree node holds a value and two references, `left` and `right`, either of which can be `None`.

```python
--8<-- "dsa/u17_trees.py:node"
```

```mermaid
flowchart TB
  A["1 (root)"] --> B["2"]
  A --> C["3"]
  B --> D["4 (leaf)"]
  B --> E["5 (leaf)"]
  C --> F["6 (leaf)"]
  C --> G["7 (leaf)"]
```

A little vocabulary helps. The top node is the *root*. Nodes with no children are *leaves*. A node together with everything below
it forms a *subtree*. The *depth* of a node is the number of edges from the root down to it. The *height* of a tree is the length
of its longest path from the root to a leaf, which some problems count in nodes and others in edges, so check each problem's
definition.

The most important fact about trees is that every subtree is itself a binary tree. That's why tree code is so often recursive:
handle the current node, recurse into `left` and `right`, and treat `None` as the base case.

### LeetCode's list format

LeetCode writes trees level by level, top to bottom and left to right, with `null` for a missing child: `[1, 2, 3, 4, 5, null, 7]`.
This builder turns such a list into nodes, which is handy for testing your own solutions locally:

```python
--8<-- "dsa/u17_trees.py:build"
```

## Depth-first traversal: three orders

A *depth-first* traversal goes as deep as it can before it goes wide: it visits a node, then everything in its left subtree, then
everything in its right subtree. Within that, there are three orders, and they differ only in *when the node itself is recorded*:
before its subtrees (*preorder*), between them (*inorder*), or after them (*postorder*).

```python
--8<-- "dsa/u17_trees.py:dfs-recursive"
```

Preorder:

<div class="stepper" data-trace="tree-preorder"></div>

Inorder:

<div class="stepper" data-trace="tree-inorder"></div>

Postorder:

<div class="stepper" data-trace="tree-postorder"></div>

Each order suits a different kind of job. Preorder sees a node before its children, so it's the natural order for passing
information *down*, from a node to its descendants, and for copying or saving a tree, since a parent is created before its
children. Inorder sees the left subtree, then the node, then the right subtree, and on a binary search tree (lesson 18.1) that
produces the values in sorted order. Postorder sees a node only after both children are finished, so it's the order for computing
something *from the children up*, like a subtree's size or height.

Every traversal visits each node once, so it takes **O(n) time**. The memory is the recursion depth, which is the height h of the
tree, so **O(h)**: about log n for a balanced tree, but n for a tree shaped like a chain.

## Without recursion: an explicit stack

Recursion uses the call stack behind the scenes. You can manage a stack yourself instead, which avoids Python's recursion limit on
very deep trees (lesson 14.1).

```python
--8<-- "dsa/u17_trees.py:dfs-iterative"
```

The iterative preorder pushes the right child *before* the left, so that the left child is popped, and visited, first. The
iterative inorder walks left as far as possible, saving the path on the stack, then visits a node and moves to its right subtree.
The tests compare both with the recursive versions on 500 random trees.

## The kinds of tree problems

Almost every tree problem is a traversal with something extra done at each node. They fall into a few families.

**Visit everything.** Traversals themselves, counting nodes, summing values, finding the maximum. Any order works.

**Transform the tree.** Mirror it, prune it, change values. Usually a short recursion that changes a node and recurses into the
children (Invert Binary Tree below).

**Compare trees.** Are two trees the same? Is one a mirror of the other? Is one a subtree of the other? Recurse into both trees in
step (Same Tree below).

**Compute bottom-up.** Height, diameter, balance, the best path sum. Each node combines answers from its children: postorder.
Lesson 17.3 is built around this.

**Pass information down.** Path sums from the root, the depth of each node, the range of values allowed in a binary search tree.
Each call receives something from its parent: preorder.

**Level by level.** Anything about rows of the tree, such as the rightmost node of each level. That needs breadth-first traversal,
lesson 17.2.

**Build or save a tree.** Serialising a tree to text and back, or building a tree from two traversals. Preorder with markers for
missing children is the standard tool (Serialize and Deserialize below).

## Spotting it in a problem

Tree problems announce themselves ("given the root of a binary tree"). The useful questions are which family the problem belongs
to and which order it needs. If the answer at a node depends on its children's answers, use postorder. If it depends on its
ancestors, pass values down in preorder. If it depends on levels or distances from the root, use breadth-first search. And if the
tree is a binary search tree, think inorder.

## Worked problems

### LeetCode 144, 94 and 145 · Binary Tree Preorder, Inorder and Postorder Traversal (Easy)

These three ask for the traversals themselves, as lists of values. The recursive versions are three lines each and differ only in
where the `append` goes. LeetCode's follow-up asks for iterative versions, and those are worth practising: the iterative preorder
and inorder are shown above. For postorder, a neat iterative trick is to do a "node, right, left" preorder and reverse the result,
because reversing "node, right, left" gives "left, right, node". Our tests check postorder exactly that way, as an independent
check on the recursive version.

### LeetCode 226 · Invert Binary Tree (Easy)

Mirror a binary tree: swap the left and right children of every node. For `[4,2,7,1,3,6,9]` the result is `[4,7,2,9,6,3,1]`.

Say it recursively: a tree is inverted when its two subtrees have each been inverted and then swapped. The base case is an empty
tree, which is its own mirror. So invert the right subtree and the left subtree, and assign them to the opposite sides.

```python
--8<-- "dsa/worked/l17_1.py:lc226"
```

Python evaluates the whole right-hand side before assigning, so both recursive calls finish before either child is replaced. Each
node is visited once: O(n) time and O(h) memory for the recursion. Swapping the children level by level with a queue works too, and
the tests use exactly that as the independent check.

### LeetCode 100 · Same Tree (Easy)

Given two trees `p` and `q`, decide whether they are identical in shape and values.

Recurse into both trees in step. If both nodes are missing, the trees match here. If only one is missing, they don't. Otherwise the
values must be equal, and the left subtrees must match, and the right subtrees must match. The line `return p is q` handles the
first two cases at once: when at least one is `None`, they're the same only if both are.

```python
--8<-- "dsa/worked/l17_1.py:lc100"
```

O(n) time, where n is the smaller tree's size, because the recursion stops at the first difference, and O(h) memory. The same
"walk two trees together" pattern solves Symmetric Tree (compare a tree's left subtree with its mirrored right subtree) and Subtree
of Another Tree, both in lesson 17.3. The tests compare the function with comparing the two trees' level-order lists.

### LeetCode 297 · Serialize and Deserialize Binary Tree (Hard)

Design a `Codec` class with `serialize(root)`, which turns a tree into a string, and `deserialize(data)`, which turns that string
back into the same tree. Any format is allowed, as long as the round trip works.

The key question is what information a traversal loses. A plain preorder list like `1,2,3` doesn't say whether 2 and 3 are the two
children of 1 or a chain going down. The fix is to record the missing children too, with a marker like `#`. With the markers, a
preorder list describes the tree exactly: reading it back, each value is a node, its left subtree comes next, and its right subtree
after that, with each `#` closing off an empty branch.

```python
--8<-- "dsa/worked/l17_1.py:lc297"
```

Deserialising reads the tokens in the same order they were written, with a shared iterator, so each recursive call consumes exactly
the tokens of its subtree. Both directions are O(n) time, with O(n) for the string and O(h) for the recursion. A level-order format,
like LeetCode's own, works too and avoids deep recursion. Our tests check the round trip on random trees with values up to ±1000,
using a fresh `Codec` for decoding, so the solution can't cheat by remembering the tree.

## Mistakes people make

Forgetting the `None` base case leads to `AttributeError: 'NoneType' object has no attribute 'left'`. Confusing the two definitions
of height, in nodes or in edges, gives answers that are off by one. Recursing down a 100,000-node chain hits the recursion limit; use
the iterative version. In serialisation, leaving out the markers for missing children makes different trees produce the same string.
And in comparisons, checking only values without checking shape says `[1,2]` and `[1,null,2]` are the same.

## Practice

--8<-- "practice-17.1.md"

## Check yourself

??? question "For the tree [1, 2, 3, 4, 5, null, 7], write the preorder, inorder and postorder sequences."
    Preorder 1 2 4 5 3 7; inorder 4 2 5 1 3 7; postorder 4 5 2 7 3 1.

??? question "Why is traversal memory O(h) and not O(n)?"
    At any moment the stack holds only the nodes on the path from the root to the current node, at most h of them.

??? question "Why does a preorder list need markers for missing children before it can be turned back into a tree?"
    Without them, different shapes give the same list. With them, every subtree's end is marked, so the shape is determined.

## Follow-ups interviewers ask

??? question "Can you do an in-order traversal without recursion?"
    Yes, with an explicit stack: go left as far as possible pushing nodes, pop one, visit it, then move to its right child. O(n) time, O(height) memory.

??? question "Can you traverse a tree in O(1) extra memory?"
    Morris traversal does it by temporarily pointing each node's in-order predecessor back at it, then undoing the links. It's worth naming; few
    interviews ask you to write it.

??? question "How would you serialise a tree so it can be rebuilt exactly?"
    Write a preorder (or level-order) list that includes a marker for every missing child. With the markers, one traversal is enough to rebuild the shape.
<div class="done-box" data-lesson="17.1"></div>
