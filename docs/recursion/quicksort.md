# 15.3 Quicksort and quickselect

*Core · about 60 minutes · builds on [6.2](../core/two-pointers-same-direction.md), [15.1](merge-sort.md), [15.2](master-theorem.md)*

Merge sort does its real work at the end, when it merges two sorted halves. Quicksort does the opposite: it does its real work at the beginning.

1. It chooses one item, the *pivot*.
2. It rearranges the list so that everything smaller than the pivot comes before it, and everything else comes after it.
3. At that moment, the pivot is in exactly the place that it will have in the sorted list. So the two sides can be sorted separately, with nothing left to combine
   afterwards.

That one rearranging step, *partitioning*, is the most useful idea in this lesson:

- It sorts in place, without the extra memory that merge sort needs.
- It leads to *quickselect*, which finds the k-th smallest item, such as the median, in expected O(n) time. That is faster than sorting. Quickselect is behind several
  common interview problems.

## The idea: partition

Take `[7, 2, 9, 4, 1, 8, 5]`, and use the last item, 5, as the pivot.

1. Walk through the other items with a reader, `k`.
2. Keep a `boundary` that marks the end of the "smaller than 5" part. It starts empty.
3. When the reader finds an item smaller than the pivot, swap it to the boundary, and move the boundary one step. (This is the read-and-write pattern from lesson 6.2.)
4. At the end, swap the pivot into the boundary position.

Now everything to the left of the pivot is smaller, everything to its right is not smaller, and the pivot is where it belongs.

<div class="stepper" data-trace="partition"></div>

```python
--8<-- "dsa/u15_sorting.py:partition"
```

Quicksort is then a few lines: partition, and sort the two sides.

```python
--8<-- "dsa/u15_sorting.py:quicksort"
```

## The cost depends on the pivot

Partitioning a range of n items costs O(n). What happens next depends on where the pivot lands:

- **Good pivots** split the range roughly in half. Then the recurrence is T(n) = 2T(n/2) + n, the same as merge sort. So the cost is **O(n log n)**.
- **Bad pivots** are always the smallest or largest item. Then one side gets n − 1 items and the other gets nothing. So T(n) = T(n − 1) + n, which adds up to **O(n²)**
  (lesson 15.2).

With "always use the last item" as the rule, an already sorted list is exactly this bad case. That is embarrassing for a sorting algorithm, because sorted input is common.

**The fix: choose the pivot *at random*.** Then no particular input is bad. For any list, the chance of choosing terrible pivots again and again is tiny. The *expected* time is
O(n log n). The extra memory is the recursion stack: O(log n), expected.

In practice, quicksort with random pivots is very fast. That is because partitioning moves items around in place, and reads memory in order.

**Two weaknesses remain in this simple version:**

- **Many *equal* items.** Every partition is lopsided, because all the items equal to the pivot go to the same side. A three-way partition, into smaller, equal and larger, fixes
  that. (The Dutch flag method of lesson 6.2 is exactly a three-way partition.)
- **Quicksort is *not stable*.** Equal items can change their order relative to each other.

## Quickselect: only recurse into one side

Now suppose that you only want the k-th smallest item, not the whole sorted list.

1. Partition once. The pivot lands at position p, which is its position in sorted order.
2. If p is the position that you want, you are done.
3. If p is too small, the answer is in the right part. If p is too large, the answer is in the left part.

Either way, the *other* side can be thrown away completely.

```python
--8<-- "dsa/u15_sorting.py:quickselect"
```

**Cost.** With random pivots, the part that is kept shrinks to about half on average. So the work is about n + n/2 + n/4 + …, which is less than 2n. That is **expected
O(n)**, better than the O(n log n) of sorting first. The worst case is still O(n²), with extremely bad luck.

The tests compare it with `sorted(a)[k − 1]` on 2,000 random lists.

Python's `statistics.median` sorts instead. That is simpler, and usually fast enough. Quickselect matters when n is large, or when the interviewer asks for better than
O(n log n).

## The kinds of partition problems

**Sorting in place.** Quicksort itself, and any problem that asks you to sort without extra memory.

**Selecting the k-th item.** The k-th smallest or largest value, the median, the k items closest to a point, the top k by some score when the order inside the top k does not
matter. All of these are quickselect: partition by the relevant key, and keep one side.

**Partitioning by a rule.** Sometimes the partition *is* the answer: all even numbers before all odd numbers, negatives before positives, colours in flag order. No recursion is
needed, only one partitioning pass with the correct test.

**Comparing with a heap.** For "top k" questions, the main alternative is a heap of size k (lesson 19.2):

| | Heap of size k | Quickselect |
| --- | --- | --- |
| time | O(n log k), always, with no bad cases | O(n) expected |
| input | works on a stream, where items arrive one at a time | needs all the items in memory, and changes their order |

In an interview, mentioning both, and the trade-off, is a strong answer.

## Spotting it in a problem

**The signs are:**

- "**k-th largest**", "**k-th smallest**", "**median**", "**top k**" or "**k closest**", especially with "the answer can be in any order";
- requests to sort or rearrange **in place**.

If the problem gives you a stream of items, or needs the top k kept up to date as items arrive, use a heap instead.

## Worked problems

### LeetCode 215 · Kth Largest Element in an Array (Medium)

Return the k-th largest item of `nums`. It is the k-th largest in sorted order, not the k-th distinct value. So in `[3,2,3,1,2,4,5,5,6]` with k = 4, the answer is 4. The
problem asks whether you can solve it without sorting.

**The k-th largest is the (n − k + 1)-th smallest.** So this is quickselect with a converted rank.

The conversion is the part that people get wrong. So check it on a tiny case: in a list of 5 items, the largest (k = 1) is the 5th smallest, and 5 − 1 + 1 = 5.

```python
--8<-- "dsa/worked/l15_3.py:lc215"
```

**Cost.** Expected O(n) time. The extra memory is O(n) here, because `kth_smallest` works on a copy, so that it does not disturb the caller's list. Working on `nums` directly
would make it O(1).

**There are three good answers to this problem.** Naming all three shows depth:

- sorting: O(n log n);
- a min-heap of size k: O(n log k);
- quickselect: O(n) expected.

Inputs with many repeated values make a two-way partition lopsided and slow. A three-way partition, or the heap, avoids that.

The tests compare this function with sorting.

### LeetCode 973 · K Closest Points to Origin (Medium)

Given points on a plane and a number k, return the k points closest to (0, 0), in any order.

**"In any order" is the clue.** We do not need the k closest points sorted. We only need them separated from the rest. One partitioning pass does that, if the pivot lands at
position k − 1.

So run quickselect with distance as the key. Stop as soon as the pivot lands at position k − 1. Then the first k points are the k closest.

**Compare *squared* distances,** x² + y². They are in the same order as the true distances, and they avoid square roots and floating-point error.

```python
--8<-- "dsa/worked/l15_3.py:lc973"
```

The partition here is the same Lomuto scheme as `partition` above, written inline so that it compares distances.

**The loop keeps one promise:** every point before `lo` is no farther than any point in `lo..hi`, and every point after `hi` is no closer. When the pivot lands at k − 1, or
the range shrinks to the single position k − 1, the first k points are the k closest.

**Cost.** Expected O(n) time.

The heap answer keeps the k closest points seen so far in a max-heap of size k. It is O(n log k). Mention it if the points arrive as a stream.

Several orders are accepted. So the tests do not compare with one fixed answer. They check that the result is k of the input points, and that no point left out is closer than
a point included.

## Mistakes people make

1. **Always using the first or last item as the pivot.** It gives O(n²) on sorted input.
2. **Recursing on `p` instead of `p − 1` or `p + 1`.** It partitions the pivot again and again.
3. **Confusing k, a rank that starts at 1, with a position that starts at 0.** You are off by one.
4. **Forgetting that quicksort is unstable.** It breaks problems where the order of equal items matters.
5. **Using quickselect when the problem needs the top k in *sorted* order.** You still have to sort those k afterwards.

## Practice

--8<-- "practice-15.3.md"

## Check yourself

??? question "After partitioning [7, 2, 9, 4, 1, 8, 5] around 5, where must 5 end up, and why?"
    At position 3. Three items (2, 4, 1) are smaller, so in sorted order 5 is the fourth item.

??? question "Why is quickselect expected O(n) while quicksort is O(n log n)?"
    Quicksort recurses into both sides, so every level of its tree costs n. Quickselect recurses into one side, so the work shrinks geometrically:
    n + n/2 + n/4 + … < 2n.

??? question "Why compare squared distances in K Closest Points?"
    Squaring keeps the order of non-negative distances, so the same points are closest. And it avoids square roots and floating-point error.

## Follow-ups interviewers ask

??? question "What's quicksort's worst case, and how do you avoid it?"
    O(n²), when the pivot is always the smallest or largest, as with sorted input and a first-element pivot. A random pivot makes that extremely unlikely.

??? question "How does quicksort handle many equal values?"
    Badly with a two-way partition, because equal items all go to one side. A three-way partition (less, equal, greater) groups them, and makes the run fast.

??? question "Quickselect or a heap for the k-th largest?"
    Quickselect is O(n) on average, but it changes the list and has an O(n²) worst case. A heap of size k is O(n log k), does not change the input, and works on a
    stream.
<div class="done-box" data-lesson="15.3"></div>
