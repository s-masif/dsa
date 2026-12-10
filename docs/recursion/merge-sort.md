# 15.1 Merge sort

*Core · about 60 minutes · builds on [6.2](../core/two-pointers-same-direction.md), [11.2](../core/linked-list-techniques.md), [14.2](recursion-trees.md)*

You've been calling `sorted` since lesson 13.1 without asking how it works. This lesson and the next three open the box.
That's worth doing for two reasons. The ideas inside sorting algorithms, splitting a problem in half, merging, partitioning,
counting, are some of the most reusable ideas in the handbook. And a few interview problems are really sorting algorithms
in disguise, so knowing the algorithm is the key to the problem.

Merge sort is the cleanest example of *divide and conquer*: split the problem into halves, solve each half recursively, and
combine the results. It's also the first algorithm we'll analyse with the recursion trees of lesson 14.2, and the analysis
is short and satisfying.

## The problem with simple sorting

The simple ways of sorting by hand, like repeatedly picking out the smallest remaining item, or inserting each new item into
its place in a sorted pile, compare items in pairs and take O(n²) time in the worst case. With 100,000 items that's on the
order of 10¹⁰ comparisons, which is minutes of work. We want O(n log n).

## The idea: divide, sort, merge

Split the list into two halves. Sort each half, recursively, by the same method; a list of zero or one item is already sorted,
which is the base case. Then *merge* the two sorted halves into one sorted list.

The merge is where the work happens, and it's easy because each half is already sorted. The smallest item still waiting
anywhere is at the front of one of the two halves, so compare the two fronts, take the smaller, and repeat. It's the
same-direction two pointers of lesson 6.2, and the linked-list merge of lesson 11.2.

<div class="stepper" data-trace="merge-step"></div>

```python
--8<-- "dsa/u15_sorting.py:merge"
```

```python
--8<-- "dsa/u15_sorting.py:merge-sort"
```

Comparing with `<=` rather than `<` makes merge sort *stable*: when two items are equal, the one from the left half, which
came first in the original list, is taken first. Stability matters when you sort records by one field and want ties to stay
in their earlier order (lesson 13.1).

## Why it's O(n log n)

Draw the recursion tree. At the top, one merge combines n items. On the next level there are two merges of n/2 items each, n
items in total. On the level after that, four merges of n/4 items, again n in total. Every level does O(n) work, because the
sublists on one level don't overlap and together contain all n items. The sizes halve from level to level, so there are about
log₂ n levels.

```text
level 0:   [ n ]                         work n
level 1:   [ n/2 ][ n/2 ]                work n
level 2:   [n/4][n/4][n/4][n/4]          work n
...        about log2 n levels           total: n log2 n
```

So merge sort takes **O(n log n) time in every case**, best and worst; it never has a bad input. The merged lists take
**O(n) extra memory**, plus O(log n) for the call stack. The tests compare it with `sorted` on 2,000 random lists and check
that it's stable.

Python's own sort, Timsort, is also a stable, merge-based O(n log n) sort, with extra tricks that make it very fast on data
that is already partly sorted. In interviews, use `sorted` unless you're asked to write a sort yourself.

## The kinds of merge-sort problems

### Sorting, plain and simple

Sometimes you're asked to implement a sort, or to sort a structure that `sorted` can't handle directly, such as a linked
list. Merge sort is the natural choice for linked lists, because it never needs to jump to a position by index: splitting uses
fast and slow pointers, and merging only walks forward. The worked problem Sort List below does exactly that.

### Merging as a tool on its own

The merge step is useful without the rest of merge sort. Merging two sorted lists, merging sorted arrays in place, or merging
k sorted lists (with a heap, lesson 19.2) all build on it. Merge Sorted Array below is the in-place version, and its trick is
to merge from the *back*.

### Counting pairs during the merge

The most surprising use of merge sort is counting. An *inversion* is a pair of positions i < j where `a[i] > a[j]`; the
number of inversions measures how unsorted a list is. During a merge, whenever an item is taken from the right half, it is
smaller than every item still waiting in the left half, and each of those forms an inversion with it. Adding up those counts
during every merge counts all the inversions in O(n log n), instead of checking all O(n²) pairs. (The tested version is
`count_inversions` in `src/dsa/u15_sorting.py`.) Count of Smaller Numbers After Self, below, is a harder variant of the same
idea.

## Spotting it in a problem

Reach for merge sort when you must **sort a linked list**, when you need a **stable** sort written by hand, or when a problem
asks you to **count pairs** (i, j) with i < j and some order relation between `a[i]` and `a[j]`: inversions, "smaller numbers
after self", "reverse pairs". The merge step alone fits any problem that combines **already sorted** sequences.

## Worked problems

### LeetCode 88 · Merge Sorted Array (Easy)

`nums1` holds m sorted numbers followed by n spare zeros, and `nums2` holds n sorted numbers. Merge `nums2` into `nums1` so
that `nums1` becomes one sorted list, in place.

Merging from the front runs into a problem immediately: writing the smallest item into `nums1[0]` would overwrite an item of
`nums1` that hasn't been looked at yet. The trick is to merge from the *back*. The spare space is at the end, so fill
`nums1` from its last position backwards, each time taking the *larger* of the two last unmerged items. Because we write from
the end, the write position is always at or after the read position in `nums1`, so nothing unread is ever overwritten.

```python
--8<-- "dsa/worked/l15_1.py:lc88"
```

The loop stops when `nums2` is used up. Whatever remains of `nums1` at that point is already in the right place, at the
front, so there's nothing left to do. (If `nums1` runs out first, the `i >= 0` check makes the loop keep copying from
`nums2`.) The time is O(m + n) and the extra memory O(1). The tests compare it with sorting the combined items.

### LeetCode 148 · Sort List (Medium)

Sort a linked list in O(n log n) time. The follow-up asks for O(1) extra memory.

Merge sort fits linked lists perfectly. Find the middle with slow and fast pointers, cut the list in two, sort both halves
recursively, and merge them with the linked-list merge from lesson 11.2. The base case is a list with zero or one node.

```python
--8<-- "dsa/worked/l15_1.py:lc148"
```

Starting `fast` at `head.next` makes `slow` stop at the end of the first half, so for a list of two nodes the halves are one
node each and the recursion always makes progress. If `fast` started at `head`, a two-node list would split into two nodes and
zero nodes, and the recursion would never end. This version takes O(n log n) time, and its memory is the recursion stack,
O(log n). Meeting the follow-up's O(1) exactly needs a bottom-up version that merges runs of length 1, 2, 4, … without
recursion; it's a good exercise once this one is solid. The tests compare the function with sorting a Python list.

### LeetCode 315 · Count of Smaller Numbers After Self (Hard)

Given `nums`, return a list where position i holds the number of items to the right of position i that are smaller than
`nums[i]`. For `[5,2,6,1]` the answer is `[2,1,1,0]`.

Checking every pair is O(n²). The merge-sort idea from the inversion count does it in O(n log n), with one change: we need a
separate count for each item, so each item must carry its original position through the sort. We sort pairs of
(value, original position).

During each merge, walk through the left half. Before placing a left item, take every right-half item that is strictly smaller
than it; those were to its right in the original list, and they're smaller. The number taken so far, `j`, is exactly how many
smaller items from the right half come after this left item, so add `j` to its count. Every pair (i, j) with i before j ends up
on opposite sides of exactly one merge, so every smaller-item-to-the-right is counted exactly once.

```python
--8<-- "dsa/worked/l15_1.py:lc315"
```

Using strictly smaller (`<`) when taking right items means equal values are *not* counted, which is what "smaller" requires.
The time is O(n log n) and the memory O(n). The other well-known solution walks from the right and uses a Fenwick tree to count
smaller values seen so far (lesson 32.1); it's equally fast. The tests compare this function with checking every pair.

## Mistakes people make

Forgetting the leftovers after the merge loop drops items, because one half always has items left when the other runs out.
Using `<` instead of `<=` in the merge still sorts but loses stability. Merging into an array from the front when the free space
is at the back overwrites unread items. Splitting a two-node linked list into "two and zero" recurses forever. And slicing in
every call costs O(n) per level, which keeps the total at O(n log n) but uses more memory than an index-based version.

## Practice

--8<-- "practice-15.1.md"

## Check yourself

??? question "Why does each level of the merge sort tree cost O(n) in total?"
    The sublists on one level don't overlap and together contain all n items, and merging costs time proportional to the
    number of items merged.

??? question "During a merge, left = [3, 8], right = [5]. How many inversions are counted when 5 is taken?"
    One: only 8 is still waiting in the left half when 5 is taken (3 was taken first).

??? question "In Merge Sorted Array, why does merging from the back never overwrite an unread item?"
    The write position is always i + j + 1, where i and j are the last unmerged positions of the two lists. While the loop
    runs, j is at least 0, so the write position is always after position i.

## Follow-ups interviewers ask

??? question "Can merge sort work in O(1) extra memory?"
    On arrays, not easily: in-place merging exists but is complicated and slow. On linked lists it does, because merging only relinks nodes.

??? question "Is merge sort stable?"
    Yes, if the merge takes from the left half when the two values are equal.

??? question "How would you sort data too big for memory?"
    External merge sort: sort chunks that fit in memory, write them out, then merge all the sorted chunks with a heap (a k-way merge, lesson 19.2).
<div class="done-box" data-lesson="15.1"></div>
