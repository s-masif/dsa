# 6.1 Two pointers from both ends

*Core · about 40 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [4.1](arrays.md), [5.1](hash-maps.md)*

**You already know** how to find a pair with a given sum using a hash map in O(n) time and O(n) space, and how to
argue a loop is correct with an invariant.

**After this lesson you'll be able to** solve pair problems on sorted data with one pointer at each end, in one pass and with no
extra memory, and explain why no answer gets skipped.

## The problem

Find two values in a **sorted** list that add up to `target`. The brute force checks all n(n − 1)/2 pairs. The hash map
from lesson 5.1 works but uses O(n) memory and ignores the fact that the list is sorted. Sorting gives information
for free: if a sum is too small, we know which way to move.

## The idea

Put one finger on the smallest value (`left`) and one on the largest (`right`) and look at their sum:

- **Equal to target:** done.
- **Too small:** `nums[left]` is paired with the **largest** remaining value and is still too small, so it can't be
  part of any answer. Discard it: `left += 1`.
- **Too large:** `nums[right]` is paired with the **smallest** remaining value and is still too large. Discard it:
  `right -= 1`.

Each step throws away one value for good, so after at most n − 1 steps the pointers meet.

<div class="stepper" data-trace="pair-sum"></div>

```python
--8<-- "dsa/u06_two_pointers.py:pair-sum"
```

## Why it works

**Invariant:** if an answer pair exists, both of its indices lie between `left` and `right` (inclusive).

- **Start:** `left = 0`, `right = n − 1` cover everything.
- **Keep:** suppose the sum is too small and we drop `left`. Any pair using index `left` has a partner at most
  `nums[right]` (everything still in range is at most that, because the list is sorted), so its sum is at most
  the current sum, which is already too small. No answer uses `left`; dropping it keeps the invariant. The
  "too large" case is the mirror image.
- **Finish:** if the pointers meet without a match, the range holds fewer than two indices, so no answer exists.

This is the argument to give in an interview. "Move the smaller one" without the reason sounds like a memorised trick.

**Time and memory:** each iteration moves one pointer one step, so at most n − 1 iterations: **O(n) time, O(1) extra space.**
If the input isn't sorted, sorting first costs O(n log n) and loses the original indices.

## The same move on a palindrome

A palindrome check compares the two ends and moves inwards. Here the pointers also skip characters that don't count:

```python
--8<-- "dsa/u06_two_pointers.py:palindrome"
```

## Extending to three: 3Sum

Find all distinct triples that sum to 0. Sort, then fix the first value `nums[i]` and run the pair search for
`-nums[i]` on the part to its right. That's n pair searches of O(n) each: **O(n²)**, compared with O(n³) for trying
every triple.

```python
--8<-- "dsa/u06_two_pointers.py:three-sum"
```

The two `skip` steps avoid duplicate triples: a repeated first value would produce the same triples again, and after a
match, a repeated second value would too. We checked this against a brute force over every triple on 1,500
random lists, including the all-zeros case.

## A different rule for moving: Container With Most Water

Given heights, choose two lines that, with the x-axis, hold the most water: area = width × the shorter height.

```python
--8<-- "dsa/u06_two_pointers.py:max-area"
```

??? question "Try it first: why is it safe to move the shorter side?"
    Say `heights[left]` is the shorter one. Any container using `left` with a partner closer than `right` is
    narrower, and its height is still at most `heights[left]`. So its area is no larger than the one just measured.
    The shorter line has already achieved its best possible container; discard it.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Using two pointers on **unsorted** data for a pair sum | Misses answers; sort first or use a hash map |
| `while left <= right` for pairs | Pairs an element with itself |
| Forgetting to move **both** pointers after a match (when collecting all answers) | Infinite loop |
| Skipping duplicates before recording the first match | Misses triples like [-1, -1, 2] |

## When to reach for it

- The input is **sorted**, or sorting doesn't lose what you need, and you want a **pair** (or triple) with a sum,
  difference or comparison property.
- Something is compared **from both ends**: palindromes, reversing in place, "container"-style area problems.
- You're asked for **O(1) extra space** where a hash map would be the obvious answer.

Not a fit when the pair condition isn't *monotonic*: two pointers rely on "too small means move left up", which needs
sorted order and a sum-like condition.

## Practice

--8<-- "practice-6.1.md"

## Quick check

??? question "In the pair-sum loop, why can `nums[left]` be discarded when the sum is too small?"
    It was paired with the largest value still in range and the sum was too small, so any other partner (no larger)
    would also be too small.

??? question "What's the time complexity of 3Sum with sorting and two pointers, and where does each part come from?"
    O(n²): O(n log n) to sort, then for each of n first values an O(n) two-pointer scan.

<div class="done-box" data-lesson="6.1"></div>
