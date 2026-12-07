# 12.3 Binary search on the answer

*Core · about 40 minutes · builds on [12.2](bounds.md)*

**You already know** how to find the boundary between "no" and "yes" in a sorted list.

**After this lesson you'll be able to** binary-search over *possible answers* instead of over an array, whenever a
yes/no check is monotonic, and apply binary search to rotated arrays.

## The problem

Koko has piles of bananas and `h` hours. Eating at speed k, a pile of p bananas takes ⌈p / k⌉ hours. What's the
**smallest** k that lets her finish in time? Trying every k from 1 upwards costs O(max pile × n).

## The idea: the answers themselves are sorted

Ask a yes/no question about a candidate answer: **"can she finish at speed k?"** If speed k works, every faster speed
works too. So over k = 1, 2, 3, … the answers look like

```text
k:          1    2    3    4    5    6 ...
finishes?   no   no   no   yes  yes  yes
```

We need the first "yes", which is the boundary search from lesson 12.2, run over numbers instead of an array.

```python
--8<-- "dsa/u12_binary_search.py:first-true"
```

```python
--8<-- "dsa/u12_binary_search.py:koko"
```

`(p + k - 1) // k` is ⌈p / k⌉ computed with integers only, which avoids floating-point rounding for large values.

**Time and memory:** the check is O(n), and the search over 1..max(piles) takes O(log max(piles)) checks: **O(n log M)** where M
is the largest pile. We checked it against trying every speed.

## How to recognise it

- The question asks for the **minimum** value that's "enough", or the **maximum** value that's "still allowed".
- You can write a function `ok(x)` that checks one candidate quickly.
- `ok` is **monotonic**: once true, it stays true as x grows (or the reverse).

Typical phrasings: "minimum speed / capacity / days so that…", "maximise the minimum distance", "split into k parts
minimising the largest sum".

## Binary search on a rotated array

A sorted array of distinct values rotated at an unknown point, such as `[4, 5, 6, 7, 0, 1, 2]`, isn't sorted, but
**one half around any `mid` always is**. That's enough to decide which half to keep.

To find the minimum, compare `nums[mid]` with `nums[hi]`: if it's larger, the drop is to the right.

```python
--8<-- "dsa/u12_binary_search.py:rotated-min"
```

To search for a target, find which half is sorted and check whether the target lies within that half's range:

```python
--8<-- "dsa/u12_binary_search.py:rotated-search"
```

Both are tested on 3,000 random rotations. With **duplicate** values the "which half is sorted" test can be
ambiguous (for example `[1, 1, 1, 0, 1]`), and the worst case becomes O(n).

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Searching a range that doesn't contain the answer | Wrong result; make sure `hi` always works (e.g. speed = largest pile) |
| A check that's not monotonic | Binary search silently returns garbage |
| Float division for ceilings | Rounding errors for large numbers; use integer ceiling |
| `nums[lo] < nums[mid]` instead of `<=` in rotated search | Fails when `lo == mid` |

## Practice

--8<-- "practice-12.3.md"

## Quick check

??? question "Why is 'can finish at speed k' monotonic?"
    A faster speed never takes more hours on any pile, so if speed k finishes in time, so does every larger k.

??? question "In find_min_rotated, why `hi = mid` and not `hi = mid - 1`?"
    When `nums[mid] <= nums[hi]`, `mid` itself may be the minimum, so it must stay in the range.

<div class="done-box" data-lesson="12.3"></div>
