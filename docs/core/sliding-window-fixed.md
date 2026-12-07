# 7.1 Fixed-size sliding window

*Core · about 30 minutes · builds on [6.2](two-pointers-same-direction.md), [2.1](../foundations/counting-steps.md)*

**You already know** how two pointers can move in the same direction through an array.

**After this lesson you'll be able to** compute something about every block of k consecutive items (sum, average,
count of vowels, letter counts) in O(n) total, instead of O(n·k).

## The problem

Given `nums` and `k`, find the largest sum of k consecutive items. The direct approach sums every block:

```python
--8<-- "dsa/u07_sliding_window.py:fixed-brute"
```

There are n − k + 1 blocks and each `sum` adds k numbers: O(n·k), which is O(n²) when k is about n/2.

## Find the waste

Compare two neighbouring blocks for `nums = [2, 1, 5, 1, 3, 2]`, k = 3:

```text
block 0:  2 + 1 + 5
block 1:      1 + 5 + 1
```

They share `1 + 5`. Each new block differs from the previous one by **one item leaving on the left and one item
entering on the right**. Recomputing the shared part is the waste.

## The idea

Keep the current block (the **window**) and its sum. To slide one step right: **add the item that enters, subtract
the item that leaves.** Each slide is O(1).

<div class="stepper" data-trace="window-fixed"></div>

```python
--8<-- "dsa/u07_sliding_window.py:fixed"
```

When `right` is the index entering the window, the index leaving is `right - k`: the window after the slide is
`right - k + 1 .. right`, which has exactly k items.

**Invariant:** after processing index `right`, `window` equals the sum of `nums[right-k+1 : right+1]`.

**Time and memory:** k steps for the first window, then one O(1) update for each of the remaining n − k positions: **O(n) time,
O(1) extra space.** We checked it against the brute force on 3,000 random lists, including all-negative ones.

## What can a window keep track of?

Anything you can **update in O(1)** when one item enters and one leaves:

| Window keeps | Enter | Leave |
| --- | --- | --- |
| A sum | `total += x` | `total -= y` |
| A count of items with a property (e.g. vowels) | `+1` if x has it | `−1` if y has it |
| Letter counts (anagram check, lesson 5.2) | `counts[x] += 1` | `counts[y] -= 1` |

A **maximum** can't be updated this simply: when the maximum leaves, you don't know the next largest. That needs a
monotonic deque (lesson 10.4).

### Example: is some window an anagram of a word?

To find whether any length-`len(p)` block of `s` is a permutation of `p`, slide a window of letter counts across `s`
and compare it with the counts of `p`:

```pycon
>>> from collections import Counter
>>> def has_permutation(p, s):
...     k = len(p)
...     need, window = Counter(p), Counter(s[:k])
...     if window == need:
...         return True
...     for right in range(k, len(s)):
...         window[s[right]] += 1
...         window[s[right - k]] -= 1
...         if window == need:
...             return True
...     return False
...
>>> has_permutation("ab", "eidbaooo"), has_permutation("ab", "eidboaoo")
(True, False)
```

Comparing two Counters costs O(number of distinct letters), at most 26 for lowercase text, so the whole scan is
O(26 · n) = O(n). (This relies on Python 3.10+, where zero counts compare equal to missing ones; lesson 5.2.)

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Removing `nums[right - k + 1]` instead of `nums[right - k]` | Window has k − 1 items |
| Forgetting to compare the very first window | Misses an answer in the first k items |
| Starting `best = 0` | Wrong when every sum is negative; start from the first window |
| Not handling k > len(nums) | Problem-specific: check the constraints |

## When to reach for it

The problem talks about **contiguous** blocks (subarray, substring) of a **given length k**, and asks for a best value,
a count, or whether one exists.

## Practice

--8<-- "practice-7.1.md"

## Quick check

??? question "Why does the fixed window not work directly for 'maximum in each window'?"
    A sum can be updated by subtracting the leaving item, but a maximum can't: if the leaving item was the maximum,
    the new maximum is unknown without looking at the whole window again.

??? question "For a window of size k ending at index `right`, which index leaves when it slides to `right + 1`?"
    `right + 1 - k`.

<div class="done-box" data-lesson="7.1"></div>
