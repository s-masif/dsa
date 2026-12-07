# 27.2 From memoization to tables

*Core · about 30 minutes · builds on [27.1](memoization.md)*

**You already know** how to write a recurrence over states and memoize it.

**After this lesson you'll be able to** turn a cached recursion into a simple loop that fills a table, choose the order to fill it
in, and shrink the table when only the last few entries matter.

## Why convert?

Memoization is often the fastest way to a correct answer, so start there. Tables avoid Python's recursion limit
(lesson 14.1) and function-call overhead, make the cost obvious, and allow the space savings below.

## The recipe

1. Make an array with one entry per state.
2. Fill in the base cases.
3. Fill the rest **in an order where every entry's dependencies are already filled.**
4. Read the answer from the entry for the starting state.

`best(i)` depends on `best(i + 1)` and `best(i + 2)`, so fill from the right:

<div class="stepper" data-trace="rob-table"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:rob-table"
```

## Saving space

Each entry needs only the two after it, so two variables are enough: **O(1) space**.

```python
--8<-- "dsa/u26_greedy_dp.py:rob-o1"
```

All four versions (brute force, memo, table, two variables) are checked against trying every allowed set of houses.

## Top-down or bottom-up?

| | Memoization (top-down) | Tabulation (bottom-up) |
| --- | --- | --- |
| Writing it | Straight from the recurrence | Needs a fill order |
| Visits | Only states actually reachable | Every state |
| Recursion limit | Yes, for deep chains | No |
| Space optimisation | Hard | Easy when dependencies are local |

In an interview, writing the recurrence and a memoized version first, then converting if asked, is a strong
approach.

## Practice

--8<-- "practice-27.2.md"

## Quick check

??? question "If `best(i)` depended on `best(i - 1)` and `best(i - 2)`, in which direction would you fill the table?"
    From small i to large i, so the smaller indices are ready first.

<div class="done-box" data-lesson="27.2"></div>
