# 28.2 Knapsack

*Core · about 40 minutes · builds on [28.1](dp-2d.md)*

**You already know** 2D DP tables.

**After this lesson you'll be able to** solve the 0/1 knapsack (each item at most once), the unbounded knapsack (items
reusable) and subset sum, and explain the loop direction that separates them.

## The problem

Items have weights and values; a bag holds at most a given capacity. Choose items (each **at most once**) to maximise
the total value. Greedy by value per weight fails: capacity 10, items (weight 6, value 30), (5, 20), (5, 20).
The first item has the best ratio (5 per unit), and taking it leaves room for nothing else: value 30. The two
lighter items together give 40.

## The DP

State: `best[i][c]` = best value using only the first i items with capacity c. For item i − 1, either leave it, or
take it (if it fits) and use the best for the remaining capacity **with the earlier items only**:

```python
--8<-- "dsa/u26_greedy_dp.py:knapsack-2d"
```

**Cost: O(n × capacity).** Note this isn't polynomial in the input *size* if capacity is huge (10⁹): knapsack DP works
when the capacity is small.

## One row, and the direction that matters

Row i only uses row i − 1, so one array can be reused. Going **downwards** through capacities, `best[c - w]` hasn't
been updated for this item yet, so each item is used at most once. Going **upwards** lets an item be reused: the
**unbounded** knapsack.

```python
--8<-- "dsa/u26_greedy_dp.py:knapsack-1d"
```

We compared all three versions with brute force over every subset (and a memoized recursion for the unbounded
case).

## Subset sum: a yes/no knapsack

"Can the numbers be split into two groups with equal sums?" is "is there a subset summing to half the total?". Values
don't matter, only reachability:

```python
--8<-- "dsa/u26_greedy_dp.py:subset-sum"
```

Many problems hide this shape: "target sum with + and − signs" becomes "subset with sum (total + target) / 2".

## Practice

--8<-- "practice-28.2.md"

## Quick check

??? question "In the one-row 0/1 knapsack, what goes wrong if the capacity loop runs upwards?"
    `best[c - w]` may already include the current item, so the item can be counted several times: you get the
    unbounded knapsack answer.

<div class="done-box" data-lesson="28.2"></div>
