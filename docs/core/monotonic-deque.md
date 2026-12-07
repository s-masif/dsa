# 10.4 Monotonic deque

*Core · about 30 minutes · builds on [10.2](queues.md), [10.3](monotonic-stack.md), [7.1](sliding-window-fixed.md)*

**You already know** the fixed-size sliding window, why it can't track a maximum by itself (lesson 7.1), and the
monotonic stack.

**After this lesson you'll be able to** report the maximum (or minimum) of every window of size k in O(n) total.

## The problem

Return the maximum of every block of k consecutive items. Recomputing `max` for each window is O(n·k). The difficulty
is the leaving item: if it was the maximum, which one is next?

## Find the waste

Inside a window, an item that has a **larger item to its right** can never be the maximum of this window or of any
later window: the larger item stays at least as long. Such items are useless and can be thrown away.

What remains, from oldest to newest, is **decreasing**, and the oldest remaining item is the window's maximum. New
items enter at the back (removing smaller ones, as in a monotonic stack); the maximum may leave from the front when it
slides out. Removing from both ends means a **deque**.

<div class="stepper" data-trace="window-max"></div>

```python
--8<-- "dsa/u10_stacks.py:window-max"
```

**Invariant:** after processing index i, the deque holds, in order, the indices in the current window that have no
larger-or-equal value to their right inside the window; their values strictly decrease from front to back, so the
front is the maximum.

**Time and memory:** every index enters once and leaves at most once: **O(n) time, O(k) extra space.** We checked it against
`max` over every window on 2,000 random cases.

## Variations

- **Minimum** of each window: reverse the comparison (`>=`), giving an increasing deque.
- Constraints like "**longest subarray where max − min ≤ limit**": keep one decreasing deque for the maximum and one
  increasing deque for the minimum inside a variable-size window (lesson 7.2).
- Some dynamic programming steps need "best value among the last k states": the same deque (lesson 29.1).

## Common mistakes

- Checking whether the front has expired with the **value** instead of the **index**.
- Recording an answer before the first window is full (`i >= k - 1`).
- Confusing which end is which: new items and useless items are handled at the **back**; expired items leave from
  the **front**. (Popping with `<` instead of `<=` also gives correct maximums; it just keeps equal values longer.)

## Practice

--8<-- "practice-10.4.md"

## Quick check

??? question "Why can a value be thrown away as soon as a larger value arrives after it?"
    The larger value is newer, so it stays in every future window that contains the smaller one, and it's larger,
    so the smaller one can never be the maximum again.

<div class="done-box" data-lesson="10.4"></div>
