# 16.2 Backtracking: permutations and constraints

*Core · about 75 minutes · builds on [16.1](backtracking-subsets.md)*

The last lesson used backtracking to list subsets and combinations, where the order of the chosen items doesn't matter. This
lesson covers the rest of the family. Permutations, where order does matter. Inputs with repeated values, where the naive
search produces the same answer several times. And constraint problems, such as placing queens on a chessboard or tracing a
word through a grid, where most of the search tree breaks the rules and the art is to notice that as early as possible.

The template doesn't change: choose, explore, undo. What changes is what counts as a valid choice at each step, and how you
remember which choices have already been made. Those two things are the whole of this lesson.

## Permutations: any unused item can come next

In a combination, the next item is always one *after* the last chosen one, which is how repeats like [1, 2] and [2, 1] are
avoided. In a permutation, [1, 2] and [2, 1] are different answers, so at every level *any* item that hasn't been used yet may
come next. The only extra state is a list of flags saying which items are in use.

```python
--8<-- "dsa/u16_backtracking.py:permutations"
```

The undo step now has two parts, popping the path and clearing the flag, and forgetting the second is a common bug. There are
n! leaves, each copied in O(n), so the time is **O(n · n!)**. That grows brutally fast: 10! is 3,628,800, so a full permutation
search only fits very small n, about 10 or fewer.

## Repeated values: skip equal siblings

With input `[1, 2, 2]`, the subset generator of lesson 16.1 produces `[1, 2]` twice, once with each 2, because it treats the two
2s as different items. The fix has two steps. First *sort*, so that equal values sit next to each other. Then, at any one level
of the loop, notice that choosing the second 2 after you've already tried the first 2 at that same level leads to exactly the same
subtree. So skip it.

```python
--8<-- "dsa/u16_backtracking.py:subsets-dup"
```

The condition is `i > start`, not `i > 0`, and that difference matters. `i > start` means "this is not the first option at this
level". Choosing the second 2 one level *deeper*, after the first 2 was chosen, is a different and valid subset, `[2, 2]`, and the
condition allows it, because at that deeper level the second 2 is the first option. The tests compare this function with all
distinct subsets on 500 random inputs.

The same idea removes duplicate *permutations* of `[1, 1, 2]`, with a slightly different test: sort, and skip `nums[i]` when it
equals `nums[i − 1]` and `nums[i − 1]` is not currently in use. That forces equal values to be used in their sorted order, so each
distinct arrangement is built exactly once.

## Constraints and pruning: N-Queens

Place n queens on an n × n chessboard so that no two attack each other: no two share a row, a column or a diagonal. Count the
ways.

Trying every placement of n queens on n² squares is hopeless. Two observations shrink the search. First, each row must hold
exactly one queen, so place them row by row, choosing only a column each time. Second, check each square as soon as you consider
it: if it's attacked by a queen already placed, don't go any further down that branch. For the check, notice that the squares on
one `\` diagonal all have the same value of `row − col`, and the squares on one `/` diagonal all have the same `row + col`. So three
sets, of used columns, used `\` diagonals and used `/` diagonals, answer "is this square attacked?" in O(1).

```python
--8<-- "dsa/u16_backtracking.py:n-queens"
```

Without pruning, even one-queen-per-row leaves nⁿ placements to examine. The attack test cuts almost all of them off near the top
of the tree, which is why LeetCode's limit of n = 9 is quick to search. The tests check the known counts 1, 0, 0, 2, 10, 4, 40, 92
for n = 1 to 8.

## Backtracking on a grid: word search

Given a grid of letters, decide whether a word can be traced through cells that are next to each other (up, down, left, right),
without using any cell twice. From each cell that matches the first letter, try to continue in all four directions. To stop a path
from reusing a cell, mark the cell while exploring from it, and *restore it afterwards*, so that other paths can still use it.

```python
--8<-- "dsa/u16_backtracking.py:word-search"
```

The mark-then-restore step is the grid version of `path.pop()`. Forgetting to restore makes cells unavailable to later paths that
should have been allowed to use them, and the function starts answering "no" when the answer is "yes".

## The kinds of constrained search

**Orderings.** Permutations, and anything that asks for "every arrangement" of a set. Track used items with flags.

**Repeated values.** Any of the shapes from lesson 16.1 or this one, when the input can contain equal values. Sort, then skip equal
siblings at the same level.

**Partitioning.** Cut a string or list into pieces that each satisfy a rule, such as being a palindrome or a word from a dictionary.
The choice at each level is *where the next piece ends*. Palindrome Partitioning below is the example.

**Placement puzzles.** N-Queens, Sudoku, colouring a map. Each level fills one slot, and fast checks (usually sets indexed by row,
column, box or diagonal) prune invalid choices immediately.

**Paths in a grid.** Word search, and other problems where a path may not revisit a cell. Mark, explore, unmark.

## Spotting it in a problem

"**All permutations**", "**all arrangements**", "**all ways to partition**", and **puzzles with rules** (Sudoku, N-Queens) are the
clear signals, along with small input sizes. A useful warning: if the problem asks only for the *number* of arrangements or the
*best* one, and the same subproblems keep reappearing, dynamic programming (Part VI) may be far faster than listing everything.

## Worked problems

### LeetCode 40 · Combination Sum II (Medium)

Find every distinct combination of `candidates` that adds up to `target`, where each candidate may be used at most once, but the list
may contain repeated values. For `[10,1,2,7,6,1,5]` and target 8 the answers are `[1,1,6]`, `[1,2,5]`, `[1,7]` and `[2,6]`.

This combines two ideas. From lesson 16.1, "choose the next item" with `i + 1`, because each candidate is used once, and a `break`
when a candidate is bigger than what's left. From this lesson, sort and skip equal siblings, so that the two 1s don't produce `[1,7]`
twice. Notice that `[1,1,6]` is still found: the second 1 is skipped only as an *alternative* to the first 1 at the same level, not
as the next choice after it.

```python
--8<-- "dsa/worked/l16_2.py:lc40"
```

The worst case is still exponential, since there can be up to 2ⁿ subsets to consider, but the sorting-based pruning makes typical
inputs fast. The tests compare the function with checking every subset and removing duplicates.

### LeetCode 131 · Palindrome Partitioning (Medium)

Split a string `s` into pieces so that every piece is a palindrome, and return every such split. For `"aab"` the answers are
`["a","a","b"]` and `["aa","b"]`.

This is the partitioning shape. At each level, the choice is where the next piece ends. Try every end position; if the piece from
the current start to that end is a palindrome, add it to the path and continue from the end. When the start reaches the end of the
string, the path is a complete split.

```python
--8<-- "dsa/worked/l16_2.py:lc131"
```

A string of length n has n − 1 places where it could be cut, so there are up to 2ⁿ⁻¹ splits, and each palindrome check costs O(n),
so the worst case is O(n · 2ⁿ). A string of identical letters makes every split valid and hits that worst case. The palindrome checks
repeat a lot of work, and a common improvement precomputes, for every pair of positions, whether the substring between them is a
palindrome, with dynamic programming (lesson 28.1). The tests compare the function with trying every set of cut positions.

### LeetCode 51 · N-Queens (Hard)

Return every solution to the n-queens puzzle as a board, where each row is a string with `Q` for the queen and `.` elsewhere. For n = 4
there are two boards.

This is the counting version from above with one change: instead of adding 1 at the bottom of the tree, we build the board. To do
that, remember which column the queen in each row was placed in, as a path. When all n rows are filled, turn the path into strings.
Everything else, the three sets and the undo steps, is the same.

```python
--8<-- "dsa/worked/l16_2.py:lc51"
```

The search explores far fewer than n! partial boards because of the pruning, and the output contains n strings of length n per
solution. It's rated Hard mainly because of the diagonal check; once you know the `row − col` and `row + col` trick, it's a short
program. The tests compare it with a brute force that tries every permutation of columns (which already guarantees one queen per row
and per column) and checks the diagonals.

## Mistakes people make

Not sorting before skipping duplicates leaves equal values apart, so duplicates remain. Writing `i > 0` instead of `i > start` loses
valid answers like `[2, 2]` or `[1,1,6]`. Forgetting to undo a mark, whether a flag, a set entry or a grid cell, makes later branches
see things as taken that aren't. And checking the rules only once an answer is complete does exponentially more work than checking
each choice as it's made.

## Practice

--8<-- "practice-16.2.md"

## Check yourself

??? question "Why does `row − col` identify a diagonal?"
    Moving one step down and right adds 1 to both the row and the column, so their difference stays the same along the
    diagonal.

??? question "Input [2, 2, 2]: how many distinct subsets?"
    Four: [], [2], [2, 2], [2, 2, 2].

??? question "In Palindrome Partitioning, what is the choice made at each level of the tree?"
    Where the next piece ends. Each palindromic choice of end position leads to a different branch.

## Follow-ups interviewers ask

??? question "How do you generate permutations without the 'used' list?"
    Swap each candidate into position i, recurse on i + 1, then swap it back. The items before i are the ones fixed so far.

??? question "How would you speed up N-Queens?"
    Keep sets (or bitmasks) of used columns and both diagonals (row − col and row + col), so checking a square is O(1).

??? question "Word Search on a big board with many words?"
    Build a trie of the words and run one search from every cell, following the trie (Word Search II, lesson 20.1), instead of one search per word.
<div class="done-box" data-lesson="16.2"></div>
