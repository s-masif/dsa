# 15.4 Counting sort

*Core · about 15 minutes · builds on [15.1](merge-sort.md), [5.2](../core/counting.md)*

**You already know** that comparison sorts take O(n log n), and how counts can be used as array indices (bucketing,
lesson 5.2).

**After this lesson you'll be able to** sort small-range integers in O(n + k) without comparing items, and say when
that beats O(n log n).

## The idea: count, then write out

If every value is an integer from 0 to k, count how many times each value occurs, then write each value out that many
times, in order.

```python
--8<-- "dsa/u15_sorting.py:counting-sort"
```

**Time and memory:** O(n) to count, O(k) to walk the counts and O(n) to write: **O(n + k) time, O(k) extra space.** It's fast
when k isn't much larger than n (exam scores 0–100, letters a–z, ages). With values up to 10⁹ it's useless.

Comparison sorts can't beat O(n log n) in the worst case; counting sort avoids that limit because it never compares
two items: it uses values as **positions**.

Related ideas: **bucket sort** (spread values into ranges, sort each bucket) and **radix sort** (counting sort on one
digit at a time, from least significant). They follow from the same principle and are rarely needed in interviews.

## When to reach for it

- Values are small integers in a known range, or can be mapped to one (letters → 0–25).
- "Sort colours" style problems with very few distinct values.
- "Top k frequent", "H-index" and similar problems where counts are bounded by n.

## Practice

--8<-- "practice-15.4.md"

## Quick check

??? question "Sort 10⁶ integers between 0 and 100. Counting sort or `sorted`?"
    Either works in practice, but counting sort is O(n + 100), linear, while `sorted` is O(n log n).

<div class="done-box" data-lesson="15.4"></div>
