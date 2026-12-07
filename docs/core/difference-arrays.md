# 8.3 Difference arrays

*Core · about 20 minutes · builds on [8.1](prefix-sums.md)*

**You already know** that a prefix sum turns a list of values into running totals.

**After this lesson you'll be able to** apply many "add v to every position from left to right" updates in O(1)
each, and recover the final array in one O(n) pass.

## The problem

Start with n zeros. Apply many updates, each adding an amount to a whole range of positions. Doing each update with
a loop costs O(length of the range), so up to O(n) per update.

## The idea: record where changes start and stop

Instead of touching every position, write down two marks: **+v where the range starts** and **−v just after it ends**.
A running total over these marks rises by v at the start and drops back at the end, which is the update we wanted.

```text
update: add 2 to positions 1..3            diff:   0 +2  0  0 -2
running total of diff:                              0  2  2  2  0
```

Overlapping updates simply add their marks together. One prefix-sum pass at the end produces every final value.

```python
--8<-- "dsa/u08_prefix.py:difference"
```

`diff` has n + 1 slots so that `right + 1` is always a valid index, even when `right` is the last position.

**Time and memory:** O(1) per update, O(n) for the final pass: **O(n + number of updates)** instead of O(n × number of updates).

Difference arrays are the reverse of prefix sums: taking the prefix sum of a difference array gives back the values.

## When to reach for it

- Many **range updates** followed by reading the final values: bookings, "car pooling" capacity checks, counting how
  many intervals cover each point.
- If you must **answer questions between updates**, you need a Fenwick or segment tree (lesson 32.1).

## Practice

--8<-- "practice-8.3.md"

## Quick check

??? question "Starting from 5 zeros, apply (0, 4, +1) and (2, 3, +5). What does diff look like, and the result?"
    diff = [1, 0, 5, 0, −5, −1]. Running totals: [1, 1, 6, 6, 1].

```pycon
>>> n, diff = 5, [0] * 6
>>> for left, right, amount in [(0, 4, 1), (2, 3, 5)]:
...     diff[left] += amount
...     diff[right + 1] -= amount
...
>>> diff
[1, 0, 5, 0, -5, -1]
>>> from itertools import accumulate
>>> list(accumulate(diff[:n]))
[1, 1, 6, 6, 1]
```

<div class="done-box" data-lesson="8.3"></div>
