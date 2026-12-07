# 19.1 Heaps and priority queues

*Core · about 40 minutes · builds on [17.2](breadth-first.md), [3.1](../foundations/logs-and-powers.md)*

**You already know** binary trees and that a sorted list makes "take the smallest" easy but insertion O(n).

**After this lesson you'll be able to** explain how a binary heap keeps the smallest item available in O(1) with O(log n)
insertions and removals, and use Python's `heapq` correctly.

## The problem

Items keep arriving, and you repeatedly need **the smallest one so far** (the next event, the cheapest path, the most
urgent task). A sorted list costs O(n) per insertion; scanning for the minimum costs O(n) per removal.

## The idea: a tree that's only partly sorted

A **min-heap** is a binary tree with one rule: **every parent is ≤ its children**. Nothing is said about left versus
right, which makes it much cheaper to maintain than a fully sorted order. The smallest item is always at the root.

The tree is kept **complete** (every level full except the last, filled from the left), so it fits in a plain list
with no references: the children of index i are at **2i + 1** and **2i + 2**, its parent at **(i − 1) // 2**. A
complete tree of n nodes has height about log₂ n.

### Push: add at the bottom, then sift up

<div class="stepper" data-trace="heap-push"></div>

### Pop: move the last item to the root, then sift down

Swap it with its **smaller** child until both children are larger.

```python
--8<-- "dsa/u19_heaps.py:min-heap"
```

Each sift follows one path between the root and a leaf: **O(log n)** per push and pop, **O(1)** to peek. We checked the heap rule after every one of thousands of random operations.

## Python's heapq

`heapq` implements the same algorithm on an ordinary list:

```pycon
>>> import heapq
>>> h = []
>>> for x in [5, 1, 4, 2]:
...     heapq.heappush(h, x)
...
>>> h[0]                          # peek
1
>>> heapq.heappop(h), heapq.heappop(h)
(1, 2)
>>> data = [9, 3, 7, 1]
>>> heapq.heapify(data)           # O(n), in place
>>> data[0]
1
>>> heapq.nlargest(2, [5, 1, 4, 2])
[5, 4]
```

Things to remember:

- `heapq` is a **min**-heap only. For a max-heap, push negated numbers (`-x`) and negate when popping.
- To order items by a priority, push **tuples** `(priority, tiebreak, item)`. The tiebreak (a counter) avoids
  comparing items that can't be compared.
- `heapify` is O(n), cheaper than n pushes (O(n log n)).
- The list is **not** sorted; only `h[0]` is guaranteed to be the minimum.

```pycon
>>> h = []
>>> heapq.heappush(h, (2, 0, "write tests")); heapq.heappush(h, (1, 1, "fix bug"))
>>> heapq.heappop(h)[2]
'fix bug'
```

## Practice

--8<-- "practice-19.1.md"

## Quick check

??? question "In a heap stored in a list, what are the children and parent of index 4?"
    Children 9 and 10; parent 1.

??? question "Why is a heap faster than a sorted list for 'insert, then take the minimum', repeated n times?"
    Each heap operation is O(log n), giving O(n log n) in total; a sorted list needs O(n) per insertion, O(n²) in
    total.

<div class="done-box" data-lesson="19.1"></div>
