# 12.2 Lower and upper bounds

*Core · about 30 minutes · builds on [12.1](binary-search.md)*

**You already know** how to find whether a value is in a sorted list.

**After this lesson you'll be able to** find the first or last position of a value, where a value would go, and how many times it
appears, all with one search pattern, and use Python's `bisect` for it.

## The problem

In `[1, 2, 2, 2, 5]`, where does the run of 2s start and end? Plain binary search returns *some* index of a 2, not
necessarily the first. Scanning outwards from it's O(n) for long runs.

## The idea: search for a boundary

Instead of "where is the target?", ask "**where is the first item that's ≥ target?**". Every item before that
position is too small and every item from it on isn't. The answer always exists (it may be the end of the list), and
it's exactly the first index of the target if the target is present.

```text
nums      1   2   2   2   5
>= 2 ?    no  yes yes yes yes      lower_bound(2) = 1
>  2 ?    no  no  no  no  yes      upper_bound(2) = 4
```

```python
--8<-- "dsa/u12_binary_search.py:lower-bound"
```

This template differs from lesson 12.1 on purpose:

| | Find exact value (12.1) | Find boundary (12.2) |
| --- | --- | --- |
| Range | `lo..hi` inclusive, `hi = n − 1` | `[lo, hi)` half-open, `hi = n` |
| Loop | `while lo <= hi` | `while lo < hi` |
| Shrink | `lo = mid + 1` or `hi = mid − 1` | `lo = mid + 1` or `hi = mid` |
| Ends with | a match or an empty range | `lo == hi` = the boundary |

**Invariant:** every index before `lo` holds a value < target; every index from `hi` on holds a value ≥ target. When
`lo == hi`, that index is the first value ≥ target. `hi = mid` is safe because `mid < hi` always, so the range still
shrinks.

From the two bounds:

- first index of target: `lower_bound` (check it's in range and equals target);
- last index of target: `upper_bound − 1`;
- number of copies: `upper_bound − lower_bound`.

## In Python: `bisect`

`bisect.bisect_left` is `lower_bound` and `bisect.bisect_right` is `upper_bound`. We checked that the hand-written versions
agree with them on 5,000 random cases.

```pycon
>>> import bisect
>>> nums = [1, 2, 2, 2, 5]
>>> bisect.bisect_left(nums, 2), bisect.bisect_right(nums, 2)
(1, 4)
>>> bisect.bisect_left(nums, 3)        # where 3 would be inserted
4
>>> bisect.bisect_right(nums, 2) - bisect.bisect_left(nums, 2)   # how many 2s
3
```

In an interview, use `bisect` when allowed, but be ready to write the template: interviewers often ask for it.
`bisect.insort` inserts in sorted position, but that insertion still shifts items: O(n).

## Common mistakes

- Mixing the two templates: `while lo <= hi` with `hi = mid` can loop forever.
- Forgetting the "not found" case: `lower_bound` can return `len(nums)`, which isn't a valid index.
- Using `lo = mid` in the boundary template: when `hi = lo + 1`, `mid = lo` and nothing changes.

## Practice

--8<-- "practice-12.2.md"

## Quick check

??? question "In [1, 3, 3, 7], what are lower_bound(3), upper_bound(3) and lower_bound(4)?"
    1, 3 and 3.

<div class="done-box" data-lesson="12.2"></div>
