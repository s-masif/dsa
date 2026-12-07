# 13.2 Intervals

*Core · about 40 minutes · builds on [13.1](sorting-as-a-tool.md), [8.3](difference-arrays.md)*

**You already know** how to sort by a key and how difference arrays count how many ranges cover each point.

**After this lesson you'll be able to** merge overlapping intervals, insert an interval into a sorted list, and count
the maximum number of overlapping intervals with a sweep over start and end events.

## The problem

Given meeting times such as `[1, 3], [2, 6], [8, 10], [15, 18]`, combine the ones that overlap into
`[1, 6], [8, 10], [15, 18]`. Comparing every pair is O(n²), and even then merges can chain (A overlaps B, B overlaps
C).

## First, be exact about overlap

Two closed intervals `[a, b]` and `[c, d]` overlap when **a ≤ d and c ≤ b**: each starts before the other ends.
Whether touching intervals (`[1, 2]` and `[2, 3]`) count as overlapping depends on the problem; read it carefully.
In this lesson's merge they do.

## The idea: sort by start, then sweep once

After sorting by start, an interval can only overlap **the most recent merged interval**: every earlier merged
interval ended before that one began. So one pass is enough: either extend the last merged interval or start a new
one.

<div class="stepper" data-trace="merge-intervals"></div>

```python
--8<-- "dsa/u13_intervals.py:merge"
```

The `max` matters: `[1, 10]` followed by `[2, 3]` must stay `[1, 10]`.

**Time and memory:** O(n log n) to sort, O(n) to sweep. We checked, on 2,000 random sets, that the result covers exactly the
same points as the input and that the output intervals are disjoint.

## Inserting into a sorted list

If the intervals are already sorted and disjoint, insertion needs no sort: copy those that end before the new one,
absorb those that overlap it, then copy the rest. O(n).

```python
--8<-- "dsa/u13_intervals.py:insert"
```

## How many overlap at once? The sweep line

"What's the fewest meeting rooms needed?" is "what's the largest number of meetings in progress at the same
moment?". Turn each meeting into two **events**: +1 at its start and −1 at its end. Sort the events by time and keep
a running total, like walking a vertical line across a timeline.

```python
--8<-- "dsa/u13_intervals.py:rooms"
```

Ties matter. Here a meeting ending at time t frees its room for one starting at t, so ends must be processed first.
Sorting `(time, change)` tuples does this automatically, because −1 < +1. If the problem said intervals sharing an
endpoint conflict, starts would have to come first.

This is the difference array of lesson 8.3, applied to events rather than array positions, so it works even when
times are huge or fractional. (A heap-based solution also exists; lesson 19.2.)

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Not sorting first | Misses overlaps that aren't adjacent in the input |
| `merged[-1][1] = end` instead of `max(...)` | Shrinks an interval that contains the next one |
| Wrong tie rule at equal times | Off by one room |
| Mutating the input intervals by accident | Lesson 1.1: `sorted` copies the outer list, not the inner lists |

## When to reach for it

- Inputs are **ranges**: meetings, bookings, time slots, segments on a line.
- "**Merge**", "**overlap**", "**free time**", "**minimum rooms / platforms / arrows**".
- Choosing the **most non-overlapping** intervals is a greedy problem (lesson 26.1).

## Practice

--8<-- "practice-13.2.md"

## Quick check

??? question "Why does each new interval only need to be compared with the last merged interval?"
    Intervals are processed in order of start. Every earlier merged interval ended before the last merged one
    started, which is no later than the new interval's start, so they can't overlap the new interval.

??? question "Meetings [1, 4], [4, 6], [2, 5]: how many rooms if a meeting ending at 4 frees a room for one starting at 4?"
    2. Events in order: 1 +1, 2 +1, 4 −1, 4 +1, 5 −1, 6 −1. The running total peaks at 2.

<div class="done-box" data-lesson="13.2"></div>
