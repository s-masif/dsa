# 10.3 Monotonic stack

*Core · about 40 minutes · builds on [10.1](stacks.md), [2.3](../foundations/cases-and-amortized.md)*

**You already know** how a stack keeps the most recent unfinished items, and the "each item handled at most once"
argument for amortized cost.

**After this lesson you'll be able to** find the next bigger (or smaller) value for every position in one pass, and use that
for problems like daily temperatures and the largest rectangle in a histogram.

## The problem

For each item, find the **first value to its right that's larger**, or −1 if none. The brute force scans right from
every position: O(n²) for a decreasing list.

## Find the waste

Read left to right. Some items are still "waiting" for a larger value. When a new value `x` arrives, it answers
**every waiting item smaller than x** at once. Which items wait? If an item is followed by a larger one, it has its
answer. So the waiting items, from oldest to newest, are **decreasing**: the newest waiting item is the smallest.

So keep the waiting items on a stack. When `x` arrives, pop while the top is smaller than `x` (each popped item's
answer is `x`), then push `x`. The stack's values always decrease from bottom to top: a **monotonic stack**.

<div class="stepper" data-trace="next-greater"></div>

```python
--8<-- "dsa/u10_stacks.py:next-greater"
```

The stack stores **indices**, not values, so we know where to write the answer and can compute distances.

**Time and memory:** every index is pushed once and popped at most once, so the inner `while` runs at most n times *in total*:
**O(n) time, O(n) space.** We checked it against the brute force on 2,000 random lists with repeated values.

## Choosing the comparison

| You want, for each item, the first value to the right that's | Pop while the top is | Stack values (bottom to top) |
| --- | --- | --- |
| strictly larger | `<` x | decreasing |
| strictly smaller | `>` x | increasing |
| larger or equal | `<=` x | strictly decreasing |

For the **previous** greater element, the answer for x is whatever remains on top **after** popping, before pushing x.

## Daily temperatures

"How many days until a warmer day?" is next-greater with distances:

```python
--8<-- "dsa/u10_stacks.py:daily-temperatures"
```

## Largest rectangle in a histogram

Bars of width 1 have given heights; find the largest rectangle inside them. A rectangle with height `heights[j]`
can stretch from **just after the previous smaller bar** to **just before the next smaller bar**. Keeping the stack's
heights increasing gives both: when bar j is popped by a lower bar at i, the next smaller to its right is i, and the
previous smaller to its left is the new top of the stack.

```python
--8<-- "dsa/u10_stacks.py:histogram"
```

Appending a height of 0 at the end forces every remaining bar to be popped and measured. We checked it against a
brute force over every range on 2,000 random histograms.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Storing values instead of indices | Can't write answers or compute widths |
| `<` versus `<=` chosen carelessly | Wrong results with equal values |
| Forgetting items left on the stack at the end | They need the "none found" answer (or a sentinel bar) |
| Thinking the nested loop is O(n²) | Count pushes and pops instead |

## When to reach for it

- "**Next / previous greater / smaller** element", "**how many days until**", "**how far can this bar extend**".
- Spans and ranges limited by the nearest larger or smaller value: histogram areas, stock spans, trapping rain water.

## Practice

--8<-- "practice-10.3.md"

## Quick check

??? question "Why are the values on the next-greater stack always decreasing?"
    A value is only pushed after every smaller value on top has been popped, so whatever lies below it's at least
    as large.

??? question "What's the total number of pops over the whole run, at most?"
    n: every index is pushed exactly once, so it can be popped at most once.

<div class="done-box" data-lesson="10.3"></div>
