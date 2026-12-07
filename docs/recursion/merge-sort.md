# 15.1 Merge sort

*Core · about 35 minutes · builds on [14.2](recursion-trees.md), [6.2](../core/two-pointers-same-direction.md)*

**You already know** how to merge two sorted sequences with two forward-moving pointers, and how to read cost from a
recursion tree.

**After this lesson you'll be able to** explain and write merge sort, derive its O(n log n) cost from the recursion
tree, and reuse its merge step to count inversions.

## The problem

Simple sorting methods (repeatedly pick the smallest remaining item, or insert each item into a sorted prefix) compare
items pairwise and take O(n²) in the worst case. With 10⁵ items that's about 10¹⁰ comparisons.

## The idea: divide, sort, merge

1. **Divide** the list into two halves.
2. **Sort** each half recursively (a list of 0 or 1 items is already sorted: the base case).
3. **Merge** the two sorted halves.

Merging is easy because each half is sorted: the smallest remaining item overall is at the front of one of them.

<div class="stepper" data-trace="merge-step"></div>

```python
--8<-- "dsa/u15_sorting.py:merge"
```

```python
--8<-- "dsa/u15_sorting.py:merge-sort"
```

Using `<=` when comparing makes merge sort **stable**: equal items keep their original order, because ties are taken
from the left half first.

## Why it's O(n log n)

Draw the recursion tree. The top level merges n items. The next level has two merges of n/2 items each, n in total.
Every level does O(n) merging work in total, and the sizes halve, so there are about log₂ n levels.

```text
level 0:   [ n ]                         work n
level 1:   [ n/2 ][ n/2 ]                work n
level 2:   [n/4][n/4][n/4][n/4]          work n
...        about log2 n levels           total: n log2 n
```

**Time:** O(n log n) in every case, best and worst. **Space:** O(n) for the merged lists (plus O(log n) stack). We checked it against `sorted` on 2,000 random lists and check stability.

Python's built-in sort (Timsort) is also a stable O(n log n) merge-based sort, with extra tricks for partly sorted
data. In interviews, use `sorted` unless asked to implement a sort.

## Reusing the merge: counting inversions

An **inversion** is a pair i < j with `a[i] > a[j]`; it measures how unsorted a list is. During a merge, when an item
is taken from the right half, it's smaller than **every item still remaining in the left half**, and each of those
forms an inversion with it. Adding `len(left) - i` at that moment counts all inversions in O(n log n) instead of
checking all O(n²) pairs. (The tested version is `count_inversions` in `src/dsa/u15_sorting.py`.)

## Common mistakes

- Forgetting the leftovers after the merge loop: one half always has items left.
- Using `<` instead of `<=` in the merge: still sorted, but no longer stable.
- Slicing creates copies: fine for clarity (O(n) per level anyway); an index-based version avoids them.

## Practice

--8<-- "practice-15.1.md"

## Quick check

??? question "Why does each level of the merge sort tree cost O(n) in total?"
    The sublists on one level are disjoint and together contain all n items, and merging costs time proportional to
    the number of items merged.

??? question "During a merge, left = [3, 8], right = [5]. How many inversions are counted when 5 is taken?"
    One: only 8 remains in the left half when 5 is taken (3 was taken first).

<div class="done-box" data-lesson="15.1"></div>
