# 16.2 Backtracking: permutations and constraints

*Core · about 40 minutes · builds on [16.1](backtracking-subsets.md), [5.1](../core/hash-maps.md)*

**You already know** the choose / explore / undo template for subsets and combinations.

**After this lesson you'll be able to** generate permutations, avoid duplicate answers when the input has repeated
values, and solve constraint problems (N-Queens, word search) by pruning with sets.

## Permutations: order matters

For permutations every unused item can come next, not only later ones. Track which items are in use:

```python
--8<-- "dsa/u16_backtracking.py:permutations"
```

**Time and memory:** n! leaves, each copied in O(n): **O(n · n!)**. Already 10! = 3,628,800, so permutation search only fits very
small n.

## Repeated values: skip equal siblings

With input `[1, 2, 2]`, the subset generator would produce `[1, 2]` twice, once with each 2. **Sort first** so equal
values are neighbours. Then, at one level of the loop, choosing the second 2 after the first leads to exactly the same
subtree, so skip it:

```python
--8<-- "dsa/u16_backtracking.py:subsets-dup"
```

The condition is `i > start`, not `i > 0`: taking the second 2 **after** taking the first one (one level deeper) is a
different, valid subset `[2, 2]`. We compared against all distinct subsets on 500 random inputs.

The same rule fixes permutations of `[1, 1, 2]`: sort, and skip `nums[i]` when it equals `nums[i − 1]` and
`nums[i − 1]` isn't currently used.

## Constraints and pruning: N-Queens

Place n queens on an n × n board so that none attack each other. Put one queen per row; for each row, try each column.
A square is attacked if its column, or one of its two diagonals, already has a queen. Squares on the same `\`
diagonal share `row − col`, and on the same `/` diagonal share `row + col`, so three sets answer "attacked?" in O(1).

```python
--8<-- "dsa/u16_backtracking.py:n-queens"
```

Without pruning there would be nⁿ placements to check; the attack test cuts almost all of them early. We checked
the known counts 1, 0, 0, 2, 10, 4, 40, 92 for n = 1 to 8.

## Backtracking on a grid: word search

Find whether a word can be traced through adjacent cells without reusing a cell. Mark a cell as used while exploring
from it, and **restore it afterwards**, so other paths can use it.

```python
--8<-- "dsa/u16_backtracking.py:word-search"
```

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Not sorting before skipping duplicates | Equal values aren't adjacent; duplicates remain |
| `i > 0` instead of `i > start` | Loses valid subsets such as [2, 2] |
| Forgetting to undo a mark (`used`, sets, grid cells) | Later branches wrongly see cells or columns as taken |
| Checking constraints only at the end | Exponentially more work: prune as early as possible |

## When to reach for it

- "All permutations / arrangements / orderings".
- Placement and puzzle problems with rules (Sudoku, N-Queens, word search).
- Small inputs; if the problem only asks for a **count** or **best** value with overlapping subproblems, dynamic
  programming (Part VI) may be far faster.

## Practice

--8<-- "practice-16.2.md"

## Quick check

??? question "Why does `row - col` identify a diagonal?"
    Moving one step down-right adds 1 to both row and column, so their difference stays the same along the diagonal.

??? question "Input [2, 2, 2]: how many distinct subsets?"
    Four: [], [2], [2, 2], [2, 2, 2].

<div class="done-box" data-lesson="16.2"></div>
