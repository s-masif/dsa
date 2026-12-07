# 28.3 Longest increasing subsequence

*Core · about 35 minutes · builds on [27.3](dp-1d.md), [12.2](../core/bounds.md)*

**You already know** 1D DP and lower-bound binary search.

**After this lesson you'll be able to** find the length of the longest strictly increasing subsequence in O(n²) with DP,
and in O(n log n) with a clever array and binary search.

## The O(n²) DP

State: `ending[i]` = length of the longest increasing subsequence that **ends at index i**. It extends the best one
ending at some earlier j with a smaller value:

```python
--8<-- "dsa/u26_greedy_dp.py:lis-n2"
```

The answer is the maximum over all i (the subsequence can end anywhere).

## The O(n log n) idea: keep the smallest possible tails

Keep `tails[k]` = the **smallest last value** of any increasing subsequence of length k + 1 seen so far. A smaller tail
is always at least as good: it's easier to extend. `tails` is always increasing, so binary search finds where each new
value fits:

- if x is larger than every tail, it extends the longest subsequence: append;
- otherwise it replaces the first tail ≥ x, giving that length a smaller ending.

```python
--8<-- "dsa/u26_greedy_dp.py:lis-fast"
```

```pycon
>>> from bisect import bisect_left
>>> tails = []
>>> for x in [10, 9, 2, 5, 3, 7, 101, 18]:
...     k = bisect_left(tails, x)
...     tails[k:k + 1] = [x]
...     print(x, tails)
...
10 [10]
9 [9]
2 [2]
5 [2, 5]
3 [2, 3]
7 [2, 3, 7]
101 [2, 3, 7, 101]
18 [2, 3, 7, 18]
```

The length of `tails` is the answer (4). `tails` itself is **not** necessarily a real subsequence; only its length is
meaningful. Using `bisect_left` gives strictly increasing; `bisect_right` would allow equal values (non-decreasing).

Both versions are checked against brute force over all subsequences.

## Practice

--8<-- "practice-28.3.md"

## Quick check

??? question "Why may a smaller tail replace a larger one for the same length?"
    Any value that could extend the subsequence with the larger tail can also extend the one with the smaller tail,
    so keeping the smaller one never loses options.

<div class="done-box" data-lesson="28.3"></div>
