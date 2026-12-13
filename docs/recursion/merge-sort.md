# 15.1 Merge sort

*Core · about 60 minutes · builds on [6.2](../core/two-pointers-same-direction.md), [11.2](../core/linked-list-techniques.md), [14.2](recursion-trees.md)*

You have used `sorted` since lesson 13.1, without asking how it works. This lesson and the next three open the box. That is worth doing for two reasons:

- The ideas inside sorting algorithms are some of the most reusable ideas in the handbook: splitting a problem in half, merging, partitioning, counting.
- Some interview problems are really sorting algorithms in disguise. Knowing the algorithm is the key to the problem.

Merge sort is the clearest example of *divide and conquer*:

1. Split the problem into halves.
2. Solve each half recursively.
3. Combine the results.

It is also the first algorithm that we analyse with the recursion trees of lesson 14.2. The analysis is short and satisfying.

## The problem with simple sorting

The simple ways of sorting by hand compare items in pairs. Examples: repeatedly picking out the smallest remaining item, or putting each new item into its place in a
sorted pile. They take O(n²) time in the worst case. With 100,000 items, that is about 10¹⁰ comparisons: minutes of work. We want O(n log n).

## The idea: divide, sort, merge

1. **Split** the list into two halves.
2. **Sort each half** recursively, by the same method. A list of zero or one item is already sorted. That is the base case.
3. ***Merge*** the two sorted halves into one sorted list.

**The merge is where the work happens.** It is easy, because each half is already sorted. The smallest item that is still waiting is at the front of one of the two halves.
So compare the two fronts, take the smaller one, and repeat. It is the same-direction two pointers of lesson 6.2, and the linked-list merge of lesson 11.2.

<div class="stepper" data-trace="merge-step"></div>

```python
--8<-- "dsa/u15_sorting.py:merge"
```

```python
--8<-- "dsa/u15_sorting.py:merge-sort"
```

**Comparing with `<=`, not `<`, makes merge sort *stable*.** When two items are equal, the one from the left half is taken first. That item came first in the original list.
Stability matters when you sort records by one field and want ties to stay in their earlier order (lesson 13.1).

## Why it's O(n log n)

Draw the recursion tree:

- At the top, one merge combines n items.
- On the next level, there are two merges of n/2 items each: n items in total.
- On the level after that, there are four merges of n/4 items: again n in total.

**Every level does O(n) work,** because the sublists on one level do not overlap, and together they contain all n items. **The sizes halve from level to level,** so there are
about log₂ n levels.

```text
level 0:   [ n ]                         work n
level 1:   [ n/2 ][ n/2 ]                work n
level 2:   [n/4][n/4][n/4][n/4]          work n
...        about log2 n levels           total: n log2 n
```

**Cost.**

- **O(n log n) time in every case,** best and worst. Merge sort never has a bad input.
- **O(n) extra memory** for the merged lists, plus O(log n) for the call stack.

The tests compare it with `sorted` on 2,000 random lists, and check that it is stable.

Python's own sort, *Timsort*, is also a stable, merge-based O(n log n) sort. It has extra methods that make it very fast on data that is already partly sorted. In interviews,
use `sorted` unless you are asked to write a sort yourself.

## The kinds of merge-sort problems

### Sorting, plain and simple

Sometimes you are asked to write a sort, or to sort a structure that `sorted` cannot handle directly, such as a linked list.

Merge sort is the natural choice for linked lists, because it never needs to jump to a position by index:

- splitting uses fast and slow pointers;
- merging only walks forwards.

The worked problem Sort List, below, does exactly that.

### Merging as a tool on its own

The merge step is useful without the rest of merge sort. These all build on it:

- merging two sorted lists;
- merging sorted arrays in place;
- merging k sorted lists (with a heap, lesson 19.2).

Merge Sorted Array, below, is the in-place version. Its trick is to merge from the *back*.

### Counting pairs during the merge

The most surprising use of merge sort is counting.

An *inversion* is a pair of positions i < j where `a[i] > a[j]`. The number of inversions measures how unsorted a list is.

During a merge, whenever an item is taken from the right half, it is smaller than every item still waiting in the left half. Each of those forms an inversion with it. Adding up
those counts during every merge counts all the inversions in O(n log n), instead of checking all O(n²) pairs. (The tested version is `count_inversions` in
`src/dsa/u15_sorting.py`.)

Count of Smaller Numbers After Self, below, is a harder variant of the same idea.

## Spotting it in a problem

Use merge sort when:

- you must **sort a linked list**;
- you need a **stable** sort that you write yourself;
- a problem asks you to **count pairs** (i, j) with i < j and some order relation between `a[i]` and `a[j]`: inversions, "smaller numbers after self", "reverse pairs".

The merge step alone fits any problem that combines **already sorted** sequences.

## Worked problems

### LeetCode 88 · Merge Sorted Array (Easy)

`nums1` holds m sorted numbers, followed by n spare zeros. `nums2` holds n sorted numbers. Merge `nums2` into `nums1`, in place, so that `nums1` becomes one sorted list.

**Merging from the front fails immediately.** Writing the smallest item into `nums1[0]` would overwrite an item of `nums1` that has not been looked at yet.

**The trick: merge from the *back*.** The spare space is at the end. So:

1. Fill `nums1` from its last position backwards.
2. Each time, take the *larger* of the two last unmerged items.

Because we write from the end, the write position is always at or after the read position in `nums1`. So nothing unread is ever overwritten.

```python
--8<-- "dsa/worked/l15_1.py:lc88"
```

**When the loop stops.** It stops when `nums2` is used up. Whatever remains of `nums1` at that point is already in the correct place, at the front. So there is nothing left to
do. (If `nums1` runs out first, the `i >= 0` check makes the loop keep copying from `nums2`.)

**Cost.** O(m + n) time and O(1) extra memory.

The tests compare it with sorting the combined items.

### LeetCode 148 · Sort List (Medium)

Sort a linked list in O(n log n) time. The follow-up asks for O(1) extra memory.

Merge sort fits linked lists perfectly:

1. Find the middle with slow and fast pointers.
2. Cut the list in two.
3. Sort both halves recursively.
4. Merge them with the linked-list merge from lesson 11.2.

The base case is a list with zero or one node.

```python
--8<-- "dsa/worked/l15_1.py:lc148"
```

**Why `fast` starts at `head.next`.** It makes `slow` stop at the end of the first half. So a list of two nodes splits into halves of one node each, and the recursion always
makes progress. If `fast` started at `head`, a two-node list would split into two nodes and zero nodes, and the recursion would never end.

**Cost.** O(n log n) time. The memory is the recursion stack, O(log n).

To meet the follow-up's O(1) exactly, you need a bottom-up version that merges runs of length 1, 2, 4, … without recursion. It is a good exercise when this one is solid.

The tests compare the function with sorting a Python list.

### LeetCode 315 · Count of Smaller Numbers After Self (Hard)

Given `nums`, return a list where position i holds the number of items to the right of position i that are smaller than `nums[i]`. For `[5,2,6,1]`, the answer is
`[2,1,1,0]`.

Checking every pair is O(n²). The merge-sort idea from the inversion count does it in O(n log n), with one change. We need a separate count for each item. So each item must
carry its original position through the sort: we sort pairs of (value, original position).

**During each merge, walk through the left half.**

1. Before you place a left item, take every right-half item that is strictly smaller than it. Those items were to its right in the original list, and they are smaller.
2. The number taken so far, `j`, is exactly how many smaller items from the right half come after this left item. Add `j` to its count.

**Why every pair is counted exactly once:** every pair (i, j) with i before j ends up on opposite sides of exactly one merge.

```python
--8<-- "dsa/worked/l15_1.py:lc315"
```

**Strictly smaller (`<`)** when taking right items means that equal values are *not* counted. That is what "smaller" requires.

**Cost.** O(n log n) time and O(n) memory.

The other well-known solution walks from the right, and uses a Fenwick tree to count the smaller values seen so far (lesson 32.1). It is equally fast.

The tests compare this function with checking every pair.

## Mistakes people make

1. **Forgetting the leftovers after the merge loop.** It drops items, because one half always has items left when the other runs out.
2. **Using `<` instead of `<=` in the merge.** It still sorts, but it loses stability.
3. **Merging into an array from the front when the free space is at the back.** It overwrites unread items.
4. **Splitting a two-node linked list into "two and zero".** It recurses forever.
5. **Slicing in every call.** It costs O(n) for each level. That keeps the total at O(n log n), but it uses more memory than a version that uses indices.

## Practice

--8<-- "practice-15.1.md"

## Check yourself

??? question "Why does each level of the merge sort tree cost O(n) in total?"
    The sublists on one level do not overlap, and together they contain all n items. Merging costs time in proportion to the number of items merged.

??? question "During a merge, left = [3, 8], right = [5]. How many inversions are counted when 5 is taken?"
    One. Only 8 is still waiting in the left half when 5 is taken (3 was taken first).

??? question "In Merge Sorted Array, why does merging from the back never overwrite an unread item?"
    The write position is always i + j + 1, where i and j are the last unmerged positions of the two lists. While the loop runs, j is at least 0. So the write
    position is always after position i.

## Follow-ups interviewers ask

??? question "Can merge sort work in O(1) extra memory?"
    On arrays, not easily: in-place merging exists, but it is complicated and slow. On linked lists, yes, because merging only changes links between nodes.

??? question "Is merge sort stable?"
    Yes, if the merge takes from the left half when the two values are equal.

??? question "How would you sort data too big for memory?"
    External merge sort: sort chunks that fit in memory and write them out. Then merge all the sorted chunks with a heap (a k-way merge, lesson 19.2).
<div class="done-box" data-lesson="15.1"></div>
