# 7.2 Variable-size sliding window

*Core · about 45 minutes · builds on [7.1](sliding-window-fixed.md), [5.2](counting.md), [2.3](../foundations/cases-and-amortized.md)*

**You already know** how to slide a window of fixed size k, updating its contents in O(1) per step.

**After this lesson you'll be able to** find the longest or shortest block that follows a rule, by growing a window on the
right and shrinking it on the left. You'll also see why this is fast even though it has a loop inside a loop.

## The problem

Find the length of the longest substring of `s` with **no repeated character**. For `"abcabcbb"` the answer is 3
(`"abc"`). The brute force checks every substring: O(n²) substrings, each checked in up to O(n): O(n³), or O(n²) with
care.

## Find the waste

Suppose `s[left:right]` has no repeats and the next character `s[right]` is already inside it. The brute force would
start again from `left + 1` and re-check characters it already knows are distinct. But we know more: **any substring
that starts at or before the earlier copy of `s[right]` and reaches `right` contains that character twice.** So the
next candidate start is just after the earlier copy, and everything between is still known to be repeat-free.

## The idea: grow right, shrink left

Keep a window `s[left : right + 1]` that always obeys the rule.

1. **Grow:** move `right` one step, adding a character.
2. **Shrink:** while the window breaks the rule, remove `s[left]` and move `left` forward.
3. **Record:** the window is valid again; update the best length.

<div class="stepper" data-trace="window-unique"></div>

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique-shrink"
```

### Why the nested loop is O(n)

The `while` sits inside the `for`, which looks like O(n²) (lesson 2.1). Count differently: **`left` only ever
increases, and never past `right`.** Over the whole run it moves at most n times in total, so the `while` body runs at
most n times *altogether*, not n times per character. Each character is added once and removed at most once: O(n)
total, the same "each item handled at most once" argument as in lesson 2.3. Extra space is O(size of the alphabet).

### A shortcut for this problem

Instead of removing characters one by one, remember where each character was last seen and **jump** `left` past it.
It returns the same answers (the tests compare both with a brute force on 2,000 random strings):

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique"
```

The condition `last_seen[ch] >= left` matters: a character seen *before* the current window doesn't count. Without
it, `"abba"` would move `left` backwards at the final `a`.

## The rule must be monotonic

Shrinking from the left only works if **removing items can never turn a valid window invalid** and **adding items can
never turn an invalid window valid** for "longest" problems (and the mirror for "shortest"). That property lets us
throw away every start position we pass.

"No repeated character" has it: a substring of a repeat-free window is repeat-free. "Sum at least target" has it **when
all numbers are positive**: shrinking can only lower the sum.

### Shortest window: shrink while valid

For **minimum length** with sum ≥ target (positive numbers), the loop shrinks *while the window is valid*, recording
each valid length before removing the left item:

```python
--8<-- "dsa/u07_sliding_window.py:min-len"
```

### When it breaks

With **negative numbers**, adding an item can make a sum smaller, so "too large, shrink" no longer guarantees that a
passed start position is useless. Those problems need prefix sums with a hash map (lesson 8.2).

## Two classic harder windows

**Longest substring with at most k changes.** A window can become one repeated letter by changing everything except
its most common letter, so it's valid when `length - most_common_count <= k`.

```python
--8<-- "dsa/u07_sliding_window.py:replacement"
```

`max(counts.values())` looks at most 26 letters for uppercase input, so each step is O(26). A well-known refinement
keeps the highest count seen so far instead of recomputing it; it's also tested, but the version above is easier to
explain correctly.

**Minimum window containing all of `t`.** Track how many characters of `t` are still `missing`. Grow until nothing is
missing, then shrink while still complete, recording each candidate.

```python
--8<-- "dsa/u07_sliding_window.py:min-window"
```

`need[ch]` may go below zero; that means the window holds more copies of `ch` than `t` needs, so removing one of them
doesn't make anything missing.

## The template

```text
left = 0
for right in range(n):
    add item right to the window state
    while window is invalid:          # "longest" problems
        remove item left; left += 1
    record answer for window left..right
```

For "shortest" problems, swap the inner condition to `while window is valid:` and record *inside* the loop before
removing.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Using `if` instead of `while` to shrink | Window can stay invalid |
| Window length `right - left` | Off by one; it's `right - left + 1` |
| Applying it to sums with negative numbers | Wrong answers; use prefix sums (8.2) |
| Recording the answer before the window is valid again | Reports invalid windows |
| Jumping `left` backwards with `last_seen` | Use `max(left, last_seen[ch] + 1)` or the `>= left` check |

## When to reach for it

- **Contiguous** subarray or substring, **longest / shortest / count of** windows obeying a rule.
- The rule is **monotonic** as the window grows or shrinks (positive numbers, "at most k distinct", "no repeats").
- Fixed length given? Use lesson 7.1 instead.

## Practice

--8<-- "practice-7.2.md"

## Quick check

??? question "Why is the grow/shrink loop O(n) even though it contains a while loop?"
    `left` and `right` each move forward at most n times over the whole run, so the total work of both loops together
    is O(n).

??? question "Why does 'longest subarray with sum at most k' break the sliding window when numbers can be negative?"
    Adding a negative number lowers the sum, so a window that was too large can become valid again later. Then
    moving `left` past a start position may discard a valid answer.

<div class="done-box" data-lesson="7.2"></div>
