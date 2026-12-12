# 17.1 Binary trees and depth-first traversal

*Core · about 60 minutes · builds on [10.1](../core/stacks.md), [11.1](../core/linked-lists.md), [14.1](../recursion/recursion.md)*

A linked list is a chain of nodes, where each node points to one next node. Let each node point to *two* nodes instead, and you get a *binary tree*.

That small change gives a structure that can describe many things: family trees, file systems, the layout of a web page, the moves in a game, and the way a
calculator reads an expression. Trees are also the shape behind several fast data structures that you will meet soon: binary search trees, heaps and tries.

This part of the handbook is about working with trees. It starts with the most basic skill: visiting every node.

- There are several orders to do it in. Choosing the correct order is often the key to a tree problem.
- Every part of a tree is itself a tree. So most of this code is recursive, and the recursion habits of lesson 14.1 are useful immediately.

## Nodes with two children

A binary tree node holds a value and two references, `left` and `right`. Either of them can be `None`.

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

Some words that help:

| Term | Meaning |
| --- | --- |
| *root* | the top node |
| *leaf* | a node with no children |
| *subtree* | a node together with everything below it |
| *depth* of a node | the number of edges from the root down to it |
| *height* of a tree | the length of its longest path from the root to a leaf. Some problems count it in nodes, and others in edges, so check each problem's definition. |

**The most important fact about trees:** every subtree is itself a binary tree. That is why tree code is so often recursive:

1. handle the current node;
2. recurse into `left` and `right`;
3. treat `None` as the base case.

### LeetCode's list format

LeetCode writes trees level by level, top to bottom and left to right, with `null` for a missing child: `[1, 2, 3, 4, 5, null, 7]`. This builder changes such a list into nodes.
It is useful for testing your own solutions on your computer:

```python
--8<-- "dsa/u17_trees.py:build"
```

## Depth-first traversal: three orders

A *depth-first* traversal goes as deep as it can before it goes wide. It visits a node, then everything in its left subtree, then everything in its right subtree.

Within that, there are three orders. They differ only in *when the node itself is recorded*:

- before its subtrees: *preorder*;
- between them: *inorder*;
- after them: *postorder*.

```python
--8<-- "dsa/u17_trees.py:dfs-recursive"
```

Preorder:

<div class="stepper" data-trace="tree-preorder"></div>

Inorder:

<div class="stepper" data-trace="tree-inorder"></div>

Postorder:

<div class="stepper" data-trace="tree-postorder"></div>

**Each order suits a different kind of job:**

| Order | What it sees | Natural use |
| --- | --- | --- |
| preorder | a node before its children | passing information *down*, from a node to its descendants; copying or saving a tree, because a parent is made before its children |
| inorder | the left subtree, then the node, then the right subtree | on a binary search tree (lesson 18.1), it gives the values in sorted order |
| postorder | a node only after both children are finished | calculating something *from the children up*, like a subtree's size or height |

**Cost.** Every traversal visits each node once, so it takes **O(n) time**. The memory is the recursion depth, which is the height h of the tree. So it is **O(h)**: about log n for a
balanced tree, but n for a tree shaped like a chain.

## Without recursion: an explicit stack

Recursion uses the call stack behind the scenes. You can manage a stack yourself instead. That avoids Python's recursion limit on very deep trees (lesson 14.1).

```python
--8<-- "dsa/u17_trees.py:dfs-iterative"
```

What each version does:

- **The iterative preorder pushes the right child *before* the left.** So the left child is popped, and visited, first.
- **The iterative inorder walks left as far as possible,** and saves the path on the stack. Then it visits a node, and moves to its right subtree.

The tests compare both with the recursive versions on 500 random trees.

## The kinds of tree problems

Almost every tree problem is a traversal, with something extra done at each node. They are in a few families:

| Family | Examples | Method |
| --- | --- | --- |
| **Visit everything** | traversals themselves, counting nodes, summing values, finding the maximum | any order works |
| **Transform the tree** | mirror it, prune it, change values | usually a short recursion that changes a node and recurses into the children (Invert Binary Tree, below) |
| **Compare trees** | are two trees the same? Is one a mirror of the other? Is one a subtree of the other? | recurse into both trees in step (Same Tree, below) |
| **Calculate bottom-up** | height, diameter, balance, the best path sum | each node combines answers from its children: postorder. Lesson 17.3 is built around this. |
| **Pass information down** | path sums from the root, the depth of each node, the range of values allowed in a binary search tree | each call receives something from its parent: preorder |
| **Level by level** | anything about rows of the tree, such as the rightmost node of each level | breadth-first traversal, lesson 17.2 |
| **Build or save a tree** | serialising a tree to text and back; building a tree from two traversals | preorder with markers for missing children is the standard tool (Serialize and Deserialize, below) |

## Spotting it in a problem

Tree problems are easy to recognise ("given the root of a binary tree"). The useful questions are: which family does the problem belong to, and which order does it need?

- **The answer at a node depends on its children's answers:** use postorder.
- **It depends on its ancestors:** pass values down, in preorder.
- **It depends on levels or distances from the root:** use breadth-first search.
- **The tree is a binary search tree:** think inorder.

## Worked problems

### LeetCode 144, 94 and 145 · Binary Tree Preorder, Inorder and Postorder Traversal (Easy)

These three ask for the traversals themselves, as lists of values. The recursive versions are three lines each, and differ only in where the `append` goes.

LeetCode's follow-up asks for iterative versions. Those are worth practising: the iterative preorder and inorder are shown above.

**For postorder, an iterative trick:** do a "node, right, left" preorder, and reverse the result. Reversing "node, right, left" gives "left, right, node". Our tests check postorder
in exactly that way, as an independent check on the recursive version.

### LeetCode 226 · Invert Binary Tree (Easy)

Mirror a binary tree: swap the left and right children of every node. For `[4,2,7,1,3,6,9]`, the result is `[4,7,2,9,6,3,1]`.

**Say it recursively:** a tree is inverted when its two subtrees have each been inverted, and then swapped. The base case is an empty tree, which is its own mirror. So invert the
right subtree and the left subtree, and assign them to the opposite sides.

```python
--8<-- "dsa/worked/l17_1.py:lc226"
```

**Why the one-line swap is safe:** Python evaluates the whole right-hand side before it assigns. So both recursive calls finish before either child is replaced.

**Cost.** Each node is visited once: O(n) time, and O(h) memory for the recursion.

Swapping the children level by level, with a queue, works too. The tests use exactly that as the independent check.

### LeetCode 100 · Same Tree (Easy)

Given two trees `p` and `q`, decide whether they are identical in shape and values.

Recurse into both trees in step:

- **Both nodes are missing:** the trees match here.
- **Only one is missing:** they do not match.
- **Otherwise:** the values must be equal, the left subtrees must match, and the right subtrees must match.

The line `return p is q` handles the first two cases at once. When at least one is `None`, they are the same only if both are.

```python
--8<-- "dsa/worked/l17_1.py:lc100"
```

**Cost.** O(n) time, where n is the size of the smaller tree, because the recursion stops at the first difference. O(h) memory.

The same "walk two trees together" pattern solves Symmetric Tree (compare a tree's left subtree with its mirrored right subtree) and Subtree of Another Tree. Both are in lesson
17.3.

The tests compare the function with comparing the two trees' level-order lists.

### LeetCode 297 · Serialize and Deserialize Binary Tree (Hard)

Design a `Codec` class with two methods:

- `serialize(root)` changes a tree into a string;
- `deserialize(data)` changes that string back into the same tree.

Any format is allowed, as long as the round trip works.

**The key question: what information does a traversal lose?** A plain preorder list like `1,2,3` does not say whether 2 and 3 are the two children of 1, or a chain going down.

**The fix:** record the missing children too, with a marker like `#`. With the markers, a preorder list describes the tree exactly. Reading it back:

- each value is a node;
- its left subtree comes next, and its right subtree after that;
- each `#` closes an empty branch.

```python
--8<-- "dsa/worked/l17_1.py:lc297"
```

**How deserialising works:** it reads the tokens in the same order that they were written, with a shared iterator. So each recursive call uses exactly the tokens of its subtree.

**Cost.** Both directions are O(n) time, with O(n) for the string and O(h) for the recursion.

A level-order format, like LeetCode's own, works too, and avoids deep recursion.

Our tests check the round trip on random trees with values up to ±1000. They use a new `Codec` for decoding, so that the solution cannot cheat by remembering the tree.

## Mistakes people make

1. **Forgetting the `None` base case.** It leads to `AttributeError: 'NoneType' object has no attribute 'left'`.
2. **Confusing the two definitions of height,** in nodes or in edges. The answers are off by one.
3. **Recursing down a 100,000-node chain.** It hits the recursion limit. Use the iterative version.
4. **In serialisation, leaving out the markers for missing children.** Different trees then produce the same string.
5. **In comparisons, checking only values without checking shape.** It says that `[1,2]` and `[1,null,2]` are the same.

## Practice

--8<-- "practice-17.1.md"

## Check yourself

??? question "For the tree [1, 2, 3, 4, 5, null, 7], write the preorder, inorder and postorder sequences."
    Preorder 1 2 4 5 3 7; inorder 4 2 5 1 3 7; postorder 4 5 2 7 3 1.

??? question "Why is traversal memory O(h) and not O(n)?"
    At any moment, the stack holds only the nodes on the path from the root to the current node: at most h of them.

??? question "Why does a preorder list need markers for missing children before it can be turned back into a tree?"
    Without them, different shapes give the same list. With them, the end of every subtree is marked, so the shape is fixed.

## Follow-ups interviewers ask

??? question "Can you do an in-order traversal without recursion?"
    Yes, with an explicit stack: go left as far as possible while pushing nodes, pop one, visit it, then move to its right child. O(n) time, O(height) memory.

??? question "Can you traverse a tree in O(1) extra memory?"
    Morris traversal does it. It temporarily points each node's in-order predecessor back at it, then undoes the links. It is worth naming; few interviews ask you to
    write it.

??? question "How would you serialise a tree so it can be rebuilt exactly?"
    Write a preorder (or level-order) list that includes a marker for every missing child. With the markers, one traversal is enough to rebuild the shape.
<div class="done-box" data-lesson="17.1"></div>
