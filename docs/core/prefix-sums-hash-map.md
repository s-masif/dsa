# 8.2 Prefix sums with a hash map

*Core · about 40 minutes · builds on [8.1](prefix-sums.md), [5.1](hash-maps.md), [7.2](sliding-window-variable.md)*

**You already know** that a range sum is a difference of two prefix sums, that a dict answers "have I seen this
value?" in O(1), and that sliding windows fail when numbers can be negative.

**After this lesson you'll be able to** count (or find) subarrays whose sum equals k in O(n), even with negative
numbers, by turning "find a range" into "find an earlier prefix".

## The problem

Count the contiguous subarrays of `nums` whose sum is exactly k. Example: `nums = [1, 2, 3]`, k = 3 has two: `[1, 2]`
and `[3]`. Checking all subarrays is O(n²). A sliding window can't be used because of negative numbers: adding an
item may lower the sum, so we can't tell which way to move.

## Turn a range into a lookup

A subarray that ends at index j and starts at index i has sum `prefix[j + 1] - prefix[i]`. We want this to equal k:

\[
prefix[j + 1] - prefix[i] = k \quad\Longleftrightarrow\quad prefix[i] = prefix[j + 1] - k .
\]

So for each end position, the question is: **how many earlier prefix sums equal (current prefix sum − k)?** That's
the Two Sum move from lesson 5.1, applied to prefix sums. Keep a dict counting the prefix sums seen so far.

<div class="stepper" data-trace="subarray-sum-k"></div>

```python
--8<-- "dsa/u08_prefix.py:subarray-sum-k"
```

`seen[0] = 1` stands for the empty prefix before index 0. Without it, subarrays that start at index 0 would be missed.

**Invariant:** before processing index j, `seen` counts the prefix sums `prefix[0..j]`, and `count` is the number of
valid subarrays ending before j.

**Time and memory:** one pass with O(1) dict work per item: **O(n) time, O(n) extra space.** We checked it against the
brute force on 2,000 random lists containing negatives and zeros.

## Variations of the same move

| Question | What to store in the dict |
| --- | --- |
| How many subarrays sum to k? | prefix sum → how many times seen |
| Longest subarray summing to k | prefix sum → **first** index where it appeared |
| Subarray with sum divisible by k | **prefix sum mod k** → count (equal remainders differ by a multiple of k) |
| Equal number of 0s and 1s | Treat 0 as −1, then "sum to 0" |

The last row shows a common trick: **recode the values** so the question becomes a sum question.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Forgetting `seen[0] = 1` | Misses subarrays starting at index 0 |
| Adding the current prefix to `seen` **before** looking up | Counts the empty subarray when k = 0 |
| Using a set instead of counts | Undercounts when a prefix sum repeats |
| Using a sliding window with negative numbers | Wrong answers |

## When to reach for it

- "**Subarray / substring** with **sum (or count) equal to k**", especially with **negative numbers or zeros**.
- "**Divisible by k**", "**equal numbers of** X and Y", "**balanced**": recode, then look for equal prefixes.
- When values are all positive, a sliding window (lesson 7.2) also works and uses O(1) space.

## Practice

--8<-- "practice-8.2.md"

## Quick check

??? question "Why is a sliding window wrong for 'subarrays summing to k' with negative numbers?"
    Shrinking the window can increase the sum (removing a negative number) and growing can decrease it, so the
    window can't decide which pointer to move without missing answers.

??? question "For 'longest subarray with sum k', why store the first index of each prefix sum, not the last?"
    The subarray runs from just after the stored index to the current one; the earliest index gives the longest one.

<div class="done-box" data-lesson="8.2"></div>
