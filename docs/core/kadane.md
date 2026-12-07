# 9.1 Kadane's algorithm and running state

*Core · about 30 minutes · builds on [8.1](prefix-sums.md), [3.3](../foundations/invariants-and-induction.md)*

**You already know** the running-minimum trick from lesson 0.2 and how to argue a loop correct with an invariant.

**After this lesson you'll be able to** find the maximum-sum contiguous subarray in one pass by keeping "the best
answer that ends right here", and adapt the idea to products.

## The problem

Find the largest sum of a non-empty contiguous subarray. For `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` the answer is 6, from
`[4, -1, 2, 1]`. The brute force tries every start and extends to every end, keeping a running sum:

```python
--8<-- "dsa/u08_prefix.py:kadane-brute"
```

That's O(n²).

## The idea: the best subarray that ends here

Ask a narrower question for each position: **what's the best sum of a subarray that ends exactly at index i?**
Such a subarray either

- is just `[nums[i]]` on its own, or
- extends the best subarray ending at `i − 1` by one item.

So `best_ending_here = max(nums[i], best_ending_here + nums[i])`. In words: **if the run so far has a negative sum,
it only drags the total down; drop it and start again here.** The overall answer is the largest
`best_ending_here` ever seen.

<div class="stepper" data-trace="kadane"></div>

```python
--8<-- "dsa/u08_prefix.py:kadane"
```

**Why it works.** Invariant after index i: `best_ending_here` is the largest sum of a subarray ending at i, and `best`
is the largest sum of any subarray ending at or before i. The step keeps both true by the two-case argument above.
Every subarray ends somewhere, so at the end `best` is the answer.

**Time and memory:** **O(n) time, O(1) extra space.** Checked against the brute force on 3,000 random lists, including
all-negative ones.

This "best answer ending at position i, built from the answer at i − 1" is your first taste of **dynamic
programming** (lesson 27.1).

## Variation: maximum product

Products behave differently: a negative number turns the **smallest** product into the **largest**. So keep both the
largest and the smallest product ending here:

```python
--8<-- "dsa/u08_prefix.py:max-product"
```

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Starting `best = 0` | Returns 0 for all-negative input instead of the largest single item |
| Resetting the run when it becomes negative but forgetting to start it at `nums[i]` | Allows an empty subarray |
| Tracking only the maximum for products | Misses `[-2, 3, -4]` = 24 |

## When to reach for it

- "**Maximum / minimum sum subarray**", "**best contiguous run**", stock-style "**best profit**".
- Any problem where the answer for a run ending at i depends only on the answer ending at i − 1.

## Practice

--8<-- "practice-9.1.md"

## Quick check

??? question "What does Kadane's algorithm return for [-3, -1, -2], and why must `best` start at nums[0]?"
    −1. The subarray must be non-empty; starting at 0 would report 0, which isn't the sum of any subarray.

??? question "How is lesson 0.2's stock problem the same idea?"
    The profit of selling on day i is price[i] minus the minimum before i; the running minimum is the "state ending
    here". Put another way, it's the maximum subarray of day-to-day price changes.

<div class="done-box" data-lesson="9.1"></div>
