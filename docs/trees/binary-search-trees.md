# 18.1 Binary search trees

*Core · about 35 minutes · builds on [17.3](tree-recursion.md), [12.1](../core/binary-search.md)*

**You already know** tree recursion and binary search on a sorted array.

**After this lesson you'll be able to** search, insert and validate in a binary search tree, use inorder traversal to read
it in sorted order, and explain why its speed depends on its height.

## The idea: binary search as a tree

A **binary search tree (BST)** keeps one rule at every node: **everything in the left subtree is smaller, everything in
the right subtree is larger.** Searching is then binary search: compare with the node, go left or right.

```python
--8<-- "dsa/u17_trees.py:bst-search"
```

Search and insert follow one root-to-leaf path: **O(h)** for height h. A balanced BST has h ≈ log₂ n, so O(log n).
Inserting already sorted values produces a chain with h = n, so O(n): the same bad case as a quicksort pivot.
Self-balancing trees (red-black, AVL) keep h = O(log n); Python has none built in, and interviews rarely ask you to
implement one. For an ordered collection with fast updates in Python, `sortedcontainers.SortedList` is the usual
tool where it's available.

## Inorder means sorted

Inorder visits the left subtree, the node, then the right subtree, so in a BST it produces the values **in
increasing order**. That gives the k-th smallest value by stopping the inorder walk after k nodes:

```python
--8<-- "dsa/u17_trees.py:bst-kth"
```

## Validating a BST: the trap

Checking only `left.val < node.val < right.val` at each node is **wrong**. In this tree every parent-child pair looks
fine, but 3 is in the right subtree of 5 and is smaller than 5:

```mermaid
flowchart TB
  A["5"] --> B["1"]
  A --> C["6"]
  C --> D["3"]
  C --> E["7"]
```

Each node must lie within **bounds inherited from all its ancestors**. Pass them down (shape 2 of lesson 17.3):

```python
--8<-- "dsa/u17_trees.py:bst-validate"
```

Equivalent check: the inorder sequence must be strictly increasing.

We tested this by inserting random values and checking the sorted inorder output, search, k-th smallest, and the trap
case above.

## Practice

--8<-- "practice-18.1.md"

## Quick check

??? question "Insert 1, 2, 3, 4, 5 in that order into an empty BST. What's its height, and what does that mean for search?"
    Height 5: every node is the right child of the previous one. Search degrades to O(n), like a linked list.

<div class="done-box" data-lesson="18.1"></div>
