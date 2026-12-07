# 6.2 Two pointers in the same direction

*Core · about 30 minutes · builds on [6.1](two-pointers-ends.md)*

**You already know** how two pointers moving towards each other rule out one value per step.

**After this lesson you'll be able to** filter or compact an array **in place** with a *read* pointer and a *write*
pointer, in O(n) time and O(1) extra space.

## The problem

A sorted list contains duplicates. Keep one copy of each value at the front, in place, and report how many there are.
The obvious approach, deleting each repeated item, costs O(n) per deletion (every later item shifts, lesson 4.1),
so O(n²) overall. Building a new list is O(n) time but O(n) extra space.

## The idea: one pointer reads, one pointer writes

- `read` visits every item, left to right.
- `write` marks the end of the part we have decided to keep; everything before `write` is final.
- When `read` finds an item worth keeping, copy it to `write` and advance `write`.

Because `write` never passes `read`, we never overwrite an item we haven't read yet.

<div class="stepper" data-trace="dedupe"></div>

```python
--8<-- "dsa/u06_two_pointers.py:dedupe"
```

**Invariant:** before each step, `nums[:write]` holds, in order, one copy of each distinct value in `nums[:read]`.
When `read` reaches the end, `nums[:write]` is the answer.

**Time and memory:** one pass, O(1) work per item: **O(n) time, O(1) extra space.**

## Same skeleton, different "keep" rule

The only thing that changes between problems is the condition for keeping an item.

| Problem | Keep `nums[read]` when |
| --- | --- |
| Remove duplicates (sorted) | it differs from the last kept value |
| Remove all copies of `val` | it's not `val` |
| Allow at most two copies (sorted) | `write < 2` or it differs from `nums[write - 2]` |
| Move zeroes to the end | it's not 0 (swap instead of copy, so zeros end up behind) |

```python
--8<-- "dsa/u06_two_pointers.py:move-zeroes"
```

Swapping instead of copying keeps every value: the non-zeros move forward in their original order and the zeros
collect behind them.

## Two sequences, one pointer each

The same-direction idea also works across two inputs. To check whether `s` is a subsequence of `t` (its letters
appear in `t` in order, not necessarily together), move through `t` and advance in `s` only on a match.

```pycon
>>> def is_subsequence(s, t):
...     i = 0
...     for ch in t:
...         if i < len(s) and s[i] == ch:
...             i += 1
...     return i == len(s)
...
>>> is_subsequence("ace", "abcde"), is_subsequence("aec", "abcde"), is_subsequence("", "x")
(True, False, True)
```

Merging two sorted lists (lessons 11.2 and 15.1) is this pattern too.

## Looking ahead: fast and slow

A third variation moves one pointer **twice as fast** as the other. It detects cycles and finds middles, and is
covered with linked lists in lesson 11.2.

## Common mistakes

- Comparing with `nums[read - 1]` instead of the last **kept** value `nums[write - 1]`: works for simple dedupe but
  breaks rules such as "at most two copies".
- Returning the list instead of the count, when the problem asks for the count and checks `nums[:k]`.
- Forgetting the empty list: the loop never runs and `write` stays 0, which is correct; check it anyway.

## When to reach for it

- "**In place**", "**O(1) extra space**", "**remove**", "**compact**", "**move X to the end**".
- Keeping the **relative order** of the items you keep.
- Walking two sequences together where each pointer only moves forward.

## Practice

--8<-- "practice-6.2.md"

## Quick check

??? question "Why can the write pointer never overwrite an item that hasn't been read?"
    `write` only increases when `read` has already passed that position, so `write <= read` at all times.

??? question "Write the keep rule for 'each value may appear at most twice' in a sorted list."
    Keep `nums[read]` if `write < 2` or `nums[read] != nums[write - 2]`.

<div class="done-box" data-lesson="6.2"></div>
