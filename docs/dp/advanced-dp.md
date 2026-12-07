# 29.1 Advanced DP families

*Extended · about 60 minutes · builds on [28.1](dp-2d.md), [17.3](../trees/tree-recursion.md), [3.4](../foundations/binary-and-bits.md)*

**You already know** how to define states, write recurrences and fill tables in the right order.

**After this lesson you'll be able to** recognise four harder state shapes: a **state machine**, an **interval**, a
**tree**, and a **set stored as a bitmask**.

## State machines: stock trading with cooldown

Unlimited buy/sell, one share at a time, and after selling you must rest one day. The index alone isn't enough: what
you may do today depends on whether you hold a share or just sold. Track the best profit for each **state** at the end
of each day, and the allowed moves between states:

```mermaid
flowchart LR
  R["resting"] -->|buy| H["holding"]
  H -->|keep| H
  H -->|sell| S["just sold"]
  S -->|rest| R
  R -->|rest| R
```

```python
--8<-- "dsa/u26_greedy_dp.py:stock-cooldown"
```

All stock-trading variants (at most k transactions, fees) are the same idea with different states.

## Intervals: burst balloons

Bursting balloon k earns `left × k × right`, where left and right are its current neighbours. The order matters in a
way that's hard to track forwards. Turn it around: choose the **last** balloon k to burst between boundaries i and j.
When it bursts, its neighbours are exactly i and j, and the two sides are independent subproblems:

```python
--8<-- "dsa/u26_greedy_dp.py:burst-balloons"
```

Interval DPs fill by **increasing interval length**, so the smaller intervals are ready. Cost here: O(n³).

## Trees: house robber on a tree

Return **two** values from each subtree: the best if this node is taken, and the best if it's not (lesson 17.3's
"return more than one thing"):

```python
--8<-- "dsa/u26_greedy_dp.py:tree-dp"
```

## Sets as bitmasks: assignment

Assign n workers to n jobs at minimum total cost. Trying all n! orders is too slow beyond about n = 10. The state is
**which jobs are already taken**, stored as a bitmask (lesson 3.4); the number of set bits says which worker is next.
2ⁿ states × n transitions: about 20 million steps for n = 20 instead of 20! orders.

```python
--8<-- "dsa/u26_greedy_dp.py:bitmask"
```

Every function in this lesson is checked against brute force (recursion over choices, all subsets, all permutations).

## Practice

--8<-- "practice-29.1.md"

## Quick check

??? question "Why does burst balloons choose the last balloon instead of the first?"
    If k bursts last between i and j, its neighbours at that moment are known (i and j), and the balloons on each
    side never interact again, so the subproblems are independent.

<div class="done-box" data-lesson="29.1"></div>
