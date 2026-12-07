# 15.3 Quicksort and quickselect

*Core · about 40 minutes · builds on [15.2](master-theorem.md), [6.2](../core/two-pointers-same-direction.md)*

**You already know** merge sort, recurrences, and the read/write pointer pattern for in-place rearranging.

**After this lesson you'll be able to** split an array around a pivot in place, explain why quicksort is usually fast but
sometimes slow, and find the k-th smallest item without sorting everything.

## The problem

Merge sort needs O(n) extra memory to merge. Can we sort **in place**? And if we only need the median or the k-th
largest item, must we sort everything (O(n log n))?

## The idea: partition

Pick a **pivot** value. Rearrange the array so every item smaller than the pivot comes before it and every other item
after it. The pivot is now in its **final sorted position**. Then sort the two sides independently.

This uses the read/write pattern of lesson 6.2: `k` reads every item; `boundary` marks the end of the "smaller" part.

<div class="stepper" data-trace="partition"></div>

```python
--8<-- "dsa/u15_sorting.py:partition"
```

```python
--8<-- "dsa/u15_sorting.py:quicksort"
```

## Cost depends on the pivot

Partitioning costs O(n). Then:

- **Good pivots** split the array roughly in half: T(n) = 2T(n/2) + n, so **O(n log n)**.
- **Bad pivots** (always the smallest or largest) leave n − 1 items on one side: T(n) = T(n − 1) + n, so **O(n²)**.
  With "last item as pivot", an already sorted list is this bad case.

Choosing the pivot **at random** makes the bad case extremely unlikely for any input: the expected time is
O(n log n). Extra space is the recursion stack, O(log n) expected.

One weakness remains in this simple version: with **many equal items**, every partition is lopsided (equal items all go
to one side). A three-way partition (smaller / equal / larger) fixes that. Quicksort is also **not stable**.

## Quickselect: only recurse into one side

To find the k-th smallest item, partition once. The pivot lands at index p, its sorted position. If p is the target
index we're done; otherwise the answer is on **one** side only, so discard the other.

```python
--8<-- "dsa/u15_sorting.py:quickselect"
```

With random pivots the sizes shrink roughly by half each round: n + n/2 + n/4 + … < 2n, so **expected O(n)**
(lesson 3.2). Worst case is still O(n²). We checked it against `sorted(a)[k - 1]` on 2,000 random lists.

For "k-th largest", ask for the (n − k + 1)-th smallest. A heap gives O(n log k) with guaranteed bounds (lesson 19.2).

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Always using the first or last item as pivot | O(n²) on sorted input |
| Recursing on `p` instead of `p - 1` / `p + 1` | The pivot is re-sorted forever |
| Confusing k (1-based rank) with an index | Off by one |
| Forgetting quicksort is unstable | Wrong when the order of equal items matters |

## Practice

--8<-- "practice-15.3.md"

## Quick check

??? question "After partitioning [7, 2, 9, 4, 1, 8, 5] around 5, where must 5 end up, and why?"
    At index 3: three items (2, 4, 1) are smaller, so in sorted order 5 is the fourth item.

??? question "Why is quickselect expected O(n) while quicksort is O(n log n)?"
    Quicksort recurses into both sides, so every level of the tree costs n. Quickselect recurses into one side,
    so the work shrinks geometrically: n + n/2 + n/4 + … < 2n.

<div class="done-box" data-lesson="15.3"></div>
