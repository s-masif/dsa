# 28.1 Two-dimensional DP

*Core · about 45 minutes · builds on [27.3](dp-1d.md)*

**You already know** one-dimensional DP: one index per state.

**After this lesson you'll be able to** solve DPs whose state needs **two** indices: paths on a grid and comparisons of
two strings (longest common subsequence, edit distance).

## Grids: count paths

Moving only right or down, every path into cell (r, c) arrives from above or from the left:

```python
--8<-- "dsa/u26_greedy_dp.py:grid-paths"
```

Blocked cells stay 0. Filling row by row guarantees the cell above and the cell to the left are ready. Minimum path
sum is the same with `min` and addition instead of a sum of counts.

## Two strings: one index into each

**Longest common subsequence (LCS):** the longest sequence of characters appearing in both strings in order (not
necessarily together). State: `L[i][j]` = LCS of the first i characters of a and the first j of b. Look at the last
characters:

- **equal:** they can end the common subsequence: `L[i-1][j-1] + 1`;
- **different:** at least one of them isn't used: `max(L[i-1][j], L[i][j-1])`.

<div class="stepper" data-trace="lcs-table"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:lcs"
```

Row 0 and column 0 stand for empty prefixes: their LCS is 0. **Cost: O(len(a) × len(b))** time and space.

**Edit distance:** fewest single-character inserts, deletes and replacements turning a into b. Same table shape; when
the last characters differ, try each operation:

```python
--8<-- "dsa/u26_greedy_dp.py:edit-distance"
```

Both are checked against brute force (all subsequences, or a memoized recursion) on random strings.

## Saving space

Each row depends only on the row above (and the current row), so two rows, O(len(b)) space, are enough. Write the full
table first; optimise only if asked.

## Practice

--8<-- "practice-28.1.md"

## Quick check

??? question "What's L[i][0] for every i, and why?"
    0: the second string's prefix is empty, so nothing can be common.

<div class="done-box" data-lesson="28.1"></div>
