# 12.1 Binary search on a sorted array

*Core · about 35 minutes · builds on [3.1](../foundations/logs-and-powers.md), [3.3](../foundations/invariants-and-induction.md)*

**You already know** that halving a range takes about log₂ n steps, and how to argue a loop is correct with an
invariant.

**After this lesson you'll be able to** write a binary search that's correct on every input, including empty lists and
missing targets, and explain why it's correct.

## The problem

Is `target` in a sorted list of a million numbers, and where? Checking every item is O(n). But sorting gives
information: comparing the target with **one** item tells you which side the target must be on.

## The idea: throw away half each time

Keep a range `lo..hi` where the target must be if it's anywhere. Look at the middle item:

- equal: found;
- smaller than the target: the target can only be **right** of the middle;
- larger: the target can only be **left** of the middle.

<div class="stepper" data-trace="binary-search"></div>

```python
--8<-- "dsa/u12_binary_search.py:search"
```

When the target is absent, the range eventually becomes empty (`lo > hi`):

<div class="stepper" data-trace="binary-search-miss"></div>

## Why it's correct

**Invariant:** if `target` is in `nums`, its index lies in `lo..hi` (inclusive).

- **Start:** `lo = 0`, `hi = n − 1` cover the whole list.
- **Keep:** if `nums[mid] < target`, every index up to `mid` holds a value ≤ `nums[mid]` (sorted), so none can be the
  target; `lo = mid + 1` keeps the invariant. The other case is symmetric.
- **Finish:** the loop ends either by returning a match, or with `lo > hi`, an empty range, so the target is absent.

**Termination:** each iteration shrinks `hi − lo` by at least one, because `mid` itself is excluded (`mid + 1` or
`mid − 1`).

**Time and memory:** the range halves each step, so at most ⌊log₂ n⌋ + 1 iterations: **O(log n) time, O(1) space.** We checked this bound for every n up to 299 and compare results with Python's `bisect` on 5,000 random cases.

## Three details that cause most bugs

1. **`while lo <= hi`**, not `<`: with `lo == hi` one candidate remains and must be checked.
2. **`lo = mid + 1` and `hi = mid - 1`**: using `lo = mid` here can loop forever when `hi = lo + 1`.
3. **`mid = (lo + hi) // 2`** is safe in Python (integers don't overflow). In Java or C++, write
   `lo + (hi - lo) / 2`.

## When to reach for it

- The data is **sorted** (or can be sorted once) and you need to **find** a value or a position.
- Constraints like n up to 10⁵ with many queries: O(log n) per query.
- More generally, whenever the answer splits the possibilities into "no" then "yes" (lessons 12.2 and 12.3).

## Practice

--8<-- "practice-12.1.md"

## Quick check

??? question "With `nums = [2, 4]` and `target = 4`, trace the loop."
    lo = 0, hi = 1, mid = 0: 2 < 4, so lo = 1. lo = 1, hi = 1, mid = 1: found. With `while lo < hi` the second
    iteration wouldn't run and the target would be missed.

??? question "Roughly how many comparisons does binary search make on a sorted list of 10⁹ items?"
    About 30, since 2³⁰ ≈ 10⁹.

<div class="done-box" data-lesson="12.1"></div>
