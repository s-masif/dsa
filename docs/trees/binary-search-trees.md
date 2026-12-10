# 18.1 Binary search trees

*Core · about 60 minutes · builds on [12.1](../core/binary-search.md), [17.3](tree-recursion.md)*

A sorted list makes searching fast, with binary search, but inserting into the middle of it is slow, because everything after the
new item has to shift. A binary search tree keeps the speed of binary search and makes inserting and deleting cheap too, by storing
the sorted order in the *shape* of a tree instead of in positions. It's the idea behind the ordered maps and sets of many languages,
and behind database indexes.

This lesson covers the one rule that makes a tree a binary search tree, the operations that follow from it, and the trap that catches
almost everyone the first time they check whether a tree obeys the rule. It also explains why a binary search tree can be very fast or
no better than a linked list, depending on its shape.

## The idea: binary search, shaped as a tree

A *binary search tree* (BST) obeys one rule at every node: every value in its left subtree is smaller than the node's value, and every
value in its right subtree is larger. Searching is then exactly binary search. Compare the target with the node; if it's smaller, the
target can only be on the left, so go left; if larger, go right; if equal, you've found it.

```python
--8<-- "dsa/u17_trees.py:bst-search"
```

Inserting walks the same path until it falls off the tree, and puts the new value there, as a leaf, where a search would have looked for
it.

Search and insert both follow one path from the root down, so they take **O(h)** time for a tree of height h. If the tree is balanced,
h is about log₂ n, so that's O(log n). But the shape depends on the order of insertion. Insert already sorted values and every new value
goes to the right of the last one, building a chain with h = n, and every operation becomes O(n). It's the same bad case as quicksort with
a poor pivot.

Self-balancing trees, such as red-black trees and AVL trees, rearrange themselves after each insertion to keep h = O(log n). Python has
none built in, and interviews rarely ask you to implement one. In Python, when you need an ordered collection with fast updates, the usual
tool is `SortedList` from the third-party `sortedcontainers` package, where it's available.

## Inorder means sorted

Inorder traversal visits the left subtree, then the node, then the right subtree. In a BST, that's "everything smaller, then this value,
then everything larger", so inorder produces the values in increasing order. That one fact solves many BST problems. The k-th smallest
value, for example, is the k-th value an inorder walk produces, so stop the walk after k nodes:

```python
--8<-- "dsa/u17_trees.py:bst-kth"
```

## Validating a BST: the trap

Here's the trap. It seems natural to check, at each node, that its left child is smaller and its right child is larger. That check is
*wrong*. In this tree every parent-child pair looks fine, but 3 sits in the right subtree of 5 and is smaller than 5:

```mermaid
flowchart TB
  A["5"] --> B["1"]
  A --> C["6"]
  C --> D["3"]
  C --> E["7"]
```

The rule is about *all* the values in a subtree, not just the children. So each node must lie within bounds set by all its ancestors:
going left from a node with value v sets an upper bound of v, and going right sets a lower bound of v. Pass the bounds down, which is
shape 2 of lesson 17.3.

```python
--8<-- "dsa/u17_trees.py:bst-validate"
```

An equivalent check uses the previous section: a tree is a valid BST exactly when its inorder sequence is strictly increasing. The tests
check this function on random trees, valid and invalid, against exactly that inorder test, and on the trap tree above.

## The kinds of BST problems

**Search, insert, delete.** The basic operations. Search and insert are short; delete is the one with real cases, worked below.

**Use the sorted order.** The k-th smallest, the closest value to a target, two values that sum to a target, converting a BST to a sorted
list, finding the next larger value. All of them use inorder, or the search path, or both.

**Use the rule to skip work.** Because the rule tells you which side a value is on, many problems only need to walk one path instead of the
whole tree. The lowest common ancestor in a BST, below, is O(h) instead of O(n) for this reason. Trimming a BST to a range and counting nodes
in a range use the same idea.

**Check or build.** Validate a BST (with bounds), build a balanced BST from a sorted list (take the middle as the root and recurse on each
half), or recover a BST where two values were swapped (look for the places where the inorder sequence decreases).

## Spotting it in a problem

The problem usually says "binary search tree" outright. When it does, ask two questions. Can inorder traversal, which gives the sorted
order, answer it? And can the BST rule tell me which side to go to, so that I only walk one path? If neither helps, the problem is really a
general tree problem, and the patterns of lesson 17.3 apply.

## Worked problems

### LeetCode 700, 701, 230 and 98 · the basic operations

Search in a BST (700) and Insert into a BST (701) are the search and insert code above; Kth Smallest Element in a BST (230) is the stopped
inorder walk; Validate Binary Search Tree (98) is the bounds check, and it's the one worth rehearsing, because the parent-child trap is what
interviewers are testing. For 701, LeetCode accepts any valid BST that contains the old values plus the new one, so our tests check exactly that
property rather than one particular shape.

### LeetCode 235 · Lowest Common Ancestor of a Binary Search Tree (Medium)

Find the lowest common ancestor of two nodes p and q in a BST.

The general solution from lesson 17.3 visits the whole tree. In a BST we can do much better by using the rule. Start at the root. If both p and
q are smaller than the current node, both are in the left subtree, and so is their lowest common ancestor, so go left. If both are larger, go
right. Otherwise they *split* here: one is on the left and one on the right, or one of them is the current node. Either way, the current node is
the deepest node that has both below it.

```python
--8<-- "dsa/worked/l18_1.py:lc235"
```

It walks a single path, so the time is O(h) and the memory O(1), since it's a loop. The tests compare it with finding the search path to each
value and taking the last node the two paths share.

### LeetCode 450 · Delete Node in a BST (Medium)

Delete the node with value `key` from a BST, if it exists, and return the root of the resulting tree, which must still be a valid BST.

First find the node, with the usual search, written recursively so that each call can reattach the possibly changed subtree to its parent. Then
there are three cases, depending on how many children the node has. With no children, just remove it: return `None` to the parent. With one child,
let that child take the node's place. With two children, there's no simple way to remove the node itself, so replace its *value* with the value
that comes right after it in sorted order, its *successor*, and delete the successor instead. The successor is the leftmost node of the right
subtree, and it has at most one child (it has no left child, by definition), so deleting it is one of the easy cases.

```python
--8<-- "dsa/worked/l18_1.py:lc450"
```

Finding the node and the successor each follow one path, so the time is O(h). Using the *predecessor* (the rightmost node of the left subtree)
works equally well, and LeetCode accepts any valid result, so our tests don't compare shapes: they check that the result is a valid BST and that
its inorder sequence is the original one with `key` removed, including when `key` isn't in the tree at all.

## Mistakes people make

Validating with parent-child comparisons only accepts trees like the trap above. Using `<=` where values must be strictly ordered, or vice versa,
contradicts the problem's rule about duplicates, so read it. Forgetting that a BST can be a chain leads to claiming O(log n) when it's O(h). In
deletion, forgetting to reattach the returned subtree (`root.left = delete_node(...)`) leaves the old node in place. And in the two-child case,
deleting the successor from the whole tree instead of from the right subtree can delete the wrong copy.

## Practice

--8<-- "practice-18.1.md"

## Check yourself

??? question "Insert 1, 2, 3, 4, 5 in that order into an empty BST. What's its height, and what does that mean for search?"
    Height 5: every node is the right child of the previous one. Search degrades to O(n), like a linked list.

??? question "Why is a parent-child check not enough to validate a BST?"
    The rule applies to whole subtrees. A node can be larger than its parent but smaller than a grandparent whose left subtree it sits in.

??? question "When deleting a node with two children, why does the successor have no left child?"
    It's the leftmost node of the right subtree, so if it had a left child, that child would be further left and would be the successor
    instead.

## Follow-ups interviewers ask

??? question "Kth Smallest in a BST if the tree changes often and you ask often?"
    Store the size of each subtree in its node. Then at each node you know how many values are on the left and can go straight down: O(height) per query.

??? question "Why is checking each node against only its children not enough to validate a BST?"
    Every value in the left subtree must be smaller than the node, not just the left child. Pass down the allowed range (low, high) instead.

??? question "What happens to BST operations on sorted input?"
    Inserting sorted values makes a chain, so every operation becomes O(n). Balanced trees (red-black, AVL) rotate to keep the height O(log n).
<div class="done-box" data-lesson="18.1"></div>
