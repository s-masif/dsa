# 19.2 Heap patterns

*Core · about 40 minutes · builds on [19.1](heaps.md), [11.2](../core/linked-list-techniques.md)*

**You already know** how a heap gives the smallest item in O(log n) per operation.

**After this lesson you'll be able to** apply the three heap patterns interviews use most: **top k**, **k-way merge**
and **two heaps** for a running median.

## Pattern 1: top k with a heap of size k

To keep the k **largest** values, keep a **min**-heap of size k: its root is the smallest of the current top k, so any
new value larger than it belongs in, and the root falls out.

```python
--8<-- "dsa/u19_heaps.py:top-k"
```

**Time and memory:** O(n log k) time, O(k) space. That beats sorting (O(n log n)) when k is small, and works on a stream where
you can't keep everything. Quickselect (lesson 15.3) is O(n) expected but needs all values at once; bucketing by count
(lesson 5.2) works for "most frequent".

## Pattern 2: merging k sorted lists

The smallest remaining item overall is one of the k list fronts. Keep the k fronts in a heap; pop the smallest and push
the next item from the same list.

```python
--8<-- "dsa/u19_heaps.py:merge-k"
```

The list index in each tuple acts as a tiebreak and says where the next item comes from. **Time and memory:** N items in total,
each pushed and popped once in a heap of size at most k: **O(N log k)**.

## Pattern 3: two heaps for a running median

Split the numbers into a **lower half** (a max-heap, stored negated) and an **upper half** (a min-heap), with the lower
half holding equally many or one more. The median is then at the top of one or both heaps.

```python
--8<-- "dsa/u19_heaps.py:median"
```

Each new number first goes into the lower half, then the lower half's largest moves up, which keeps every lower value ≤
every upper value. Finally the sizes are rebalanced. **O(log n) per insert, O(1) per median.** We checked it against
`statistics.median` after each of 2,000 random insertions.

## Recognising heap problems

- "**k largest / smallest / closest / most frequent**".
- "**Merge k sorted**" lists, arrays or streams.
- "**Median** of a stream", or balancing two halves.
- Repeatedly picking the **cheapest / earliest / most urgent** item while new ones arrive: scheduling, Dijkstra
  (lesson 24.1).

## Practice

--8<-- "practice-19.2.md"

## Quick check

??? question "Why does 'k largest' use a min-heap, not a max-heap?"
    The heap must quickly reveal which of the current top k to drop: the smallest one, which a min-heap keeps at the
    root.

<div class="done-box" data-lesson="19.2"></div>
