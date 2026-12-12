# 18.1 Binary search trees

*Core · about 60 minutes · builds on [12.1](../core/binary-search.md), [17.3](tree-recursion.md)*

A sorted list makes searching fast, with binary search. But inserting into the middle of it is slow, because everything after the new item must shift.

A *binary search tree* keeps the speed of binary search, and makes inserting and deleting cheap too. It does this by storing the sorted order in the *shape* of a
tree, not in positions. It is the idea behind the ordered maps and sets of many languages, and behind database indexes.

This lesson covers:

- the one rule that makes a tree a binary search tree;
- the operations that come from it;
- the trap that catches almost everyone the first time they check whether a tree obeys the rule;
- why a binary search tree can be very fast, or no better than a linked list, depending on its shape.

## The idea: binary search, shaped as a tree

A *binary search tree* (BST) obeys one rule at every node:

> Every value in its left subtree is smaller than the node's value. Every value in its right subtree is larger.

Searching is then exactly binary search. Compare the target with the node:

- **smaller:** the target can only be on the left, so go left;
- **larger:** go right;
- **equal:** you have found it.

```python
--8<-- "dsa/u17_trees.py:bst-search"
```

**Inserting** walks the same path until it falls off the tree. It puts the new value there, as a leaf, where a search would have looked for it.

**Cost.** Search and insert both follow one path from the root down. So they take **O(h)** time for a tree of height h.

- If the tree is balanced, h is about log₂ n, so that is O(log n).
- But the shape depends on the order of insertion. Insert values that are already sorted, and every new value goes to the right of the last one. That builds a chain with h = n,
  and every operation becomes O(n). It is the same bad case as quicksort with a poor pivot.

*Self-balancing trees*, such as red-black trees and AVL trees, rearrange themselves after each insertion to keep h = O(log n). Python has none built in, and interviews rarely ask you
to write one. In Python, when you need an ordered collection with fast updates, the usual tool is `SortedList`, from the third-party `sortedcontainers` package, where it is
available.

## Inorder means sorted

Inorder traversal visits the left subtree, then the node, then the right subtree. In a BST, that is "everything smaller, then this value, then everything larger". So **inorder gives
the values in increasing order.**

That one fact solves many BST problems. For example, the k-th smallest value is the k-th value that an inorder walk produces. So stop the walk after k nodes:

```python
--8<-- "dsa/u17_trees.py:bst-kth"
```

## Validating a BST: the trap

Here is the trap. It seems natural to check, at each node, that its left child is smaller and its right child is larger. **That check is *wrong*.**

In this tree, every parent-child pair looks correct. But 3 is in the right subtree of 5, and it is smaller than 5:

```mermaid
flowchart TB
  A["5"] --> B["1"]
  A --> C["6"]
  C --> D["3"]
  C --> E["7"]
```

The rule is about *all* the values in a subtree, not only the children. So each node must be within limits that all its ancestors set:

- going left from a node with value v sets an upper limit of v;
- going right sets a lower limit of v.

Pass the limits down. That is shape 2 of lesson 17.3.

```python
--8<-- "dsa/u17_trees.py:bst-validate"
```

**An equivalent check** uses the previous section: a tree is a valid BST exactly when its inorder sequence is strictly increasing.

The tests check this function on random trees, valid and invalid, against exactly that inorder test, and on the trap tree above.

## The kinds of BST problems

**Search, insert, delete.** The basic operations. Search and insert are short. Delete is the one with real cases, worked below.

**Use the sorted order.** The k-th smallest, the closest value to a target, two values that add up to a target, converting a BST to a sorted list, finding the next larger value. All
of them use inorder, or the search path, or both.

**Use the rule to skip work.** The rule tells you which side a value is on. So many problems only need to walk one path, not the whole tree. For this reason, the lowest common
ancestor in a BST, below, is O(h) instead of O(n). Trimming a BST to a range, and counting nodes in a range, use the same idea.

**Check or build.**

- Validate a BST (with limits).
- Build a balanced BST from a sorted list: take the middle as the root, and recurse on each half.
- Recover a BST where two values were swapped: look for the places where the inorder sequence decreases.

## Spotting it in a problem

The problem usually says "binary search tree" directly. When it does, ask two questions:

1. Can inorder traversal, which gives the sorted order, answer it?
2. Can the BST rule tell me which side to go to, so that I only walk one path?

If neither helps, the problem is really a general tree problem, and the patterns of lesson 17.3 apply.

## Worked problems

### LeetCode 700, 701, 230 and 98 · the basic operations

| Problem | Code |
| --- | --- |
| Search in a BST (700) | the search code above |
| Insert into a BST (701) | the insert code above |
| Kth Smallest Element in a BST (230) | the stopped inorder walk |
| Validate Binary Search Tree (98) | the limits check |

Validate is the one worth practising, because the parent-child trap is what interviewers are testing.

For 701, LeetCode accepts any valid BST that contains the old values plus the new one. So our tests check exactly that property, not one particular shape.

### LeetCode 235 · Lowest Common Ancestor of a Binary Search Tree (Medium)

Find the lowest common ancestor of two nodes p and q in a BST.

The general solution from lesson 17.3 visits the whole tree. In a BST, we can do much better by using the rule. Start at the root:

- **Both p and q are smaller than the current node:** both are in the left subtree, and so is their lowest common ancestor. Go left.
- **Both are larger:** go right.
- **Otherwise, they *split* here:** one is on the left and one is on the right, or one of them is the current node. Either way, the current node is the deepest node that has both
  below it.

```python
--8<-- "dsa/worked/l18_1.py:lc235"
```

**Cost.** It walks a single path, so the time is O(h). The memory is O(1), because it is a loop.

The tests compare it with finding the search path to each value, and taking the last node that the two paths share.

### LeetCode 450 · Delete Node in a BST (Medium)

Delete the node with value `key` from a BST, if it exists. Return the root of the resulting tree, which must still be a valid BST.

**First, find the node** with the usual search. Write it recursively, so that each call can reattach the subtree, which may have changed, to its parent.

**Then there are three cases,** depending on how many children the node has:

| Children | What to do |
| --- | --- |
| none | remove it: return `None` to the parent |
| one | let that child take the node's place |
| two | there is no simple way to remove the node itself. So replace its *value* with the value that comes right after it in sorted order, its *successor*. Then delete the successor instead. |

**Why the two-child case becomes easy:** the successor is the leftmost node of the right subtree. By definition, it has no left child, so it has at most one child. So deleting it is
one of the easy cases.

```python
--8<-- "dsa/worked/l18_1.py:lc450"
```

**Cost.** Finding the node and finding the successor each follow one path. So the time is O(h).

Using the *predecessor* (the rightmost node of the left subtree) works equally well. LeetCode accepts any valid result. So our tests do not compare shapes. They check two things,
including when `key` is not in the tree at all:

- the result is a valid BST;
- its inorder sequence is the original one, with `key` removed.

## Mistakes people make

1. **Validating with parent-child comparisons only.** It accepts trees like the trap above.
2. **Using `<=` where values must be strictly ordered, or the opposite.** It contradicts the problem's rule about duplicates. So read that rule.
3. **Forgetting that a BST can be a chain.** It leads to claiming O(log n) when it is O(h).
4. **In deletion, forgetting to reattach the returned subtree** (`root.left = delete_node(...)`). It leaves the old node in place.
5. **In the two-child case, deleting the successor from the whole tree instead of from the right subtree.** It can delete the wrong copy.

## Practice

--8<-- "practice-18.1.md"

## Check yourself

??? question "Insert 1, 2, 3, 4, 5 in that order into an empty BST. What's its height, and what does that mean for search?"
    Height 5 (counted in nodes): every node is the right child of the previous one. Search becomes O(n), like a linked list.

??? question "Why is a parent-child check not enough to validate a BST?"
    The rule applies to whole subtrees. A node can be larger than its parent, but smaller than a grandparent whose left subtree it is in.

??? question "When deleting a node with two children, why does the successor have no left child?"
    It is the leftmost node of the right subtree. If it had a left child, that child would be further left, and it would be the successor instead.

## Follow-ups interviewers ask

??? question "Kth Smallest in a BST if the tree changes often and you ask often?"
    Store the size of each subtree in its node. Then at each node, you know how many values are on the left, and you can go directly down: O(height) for each query.

??? question "Why is checking each node against only its children not enough to validate a BST?"
    Every value in the left subtree must be smaller than the node, not only the left child. Pass down the allowed range (low, high) instead.

??? question "What happens to BST operations on sorted input?"
    Inserting sorted values makes a chain, so every operation becomes O(n). Balanced trees (red-black, AVL) rotate to keep the height O(log n).
<div class="done-box" data-lesson="18.1"></div>
