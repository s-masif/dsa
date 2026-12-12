# 16.2 Backtracking: permutations and constraints

*Core · about 75 minutes · builds on [16.1](backtracking-subsets.md)*

Lesson 16.1 used backtracking to list subsets and combinations, where the order of the chosen items does not matter. This lesson covers the rest of the family:

- **Permutations,** where order does matter.
- **Inputs with repeated values,** where the naive search produces the same answer several times.
- **Constraint problems,** such as placing queens on a chessboard or tracing a word through a grid. Here, most of the search tree breaks the rules, and the skill is to
  notice that as early as possible.

The template does not change: choose, explore, undo. Two things change, and they are the whole of this lesson:

1. what counts as a valid choice at each step;
2. how you remember which choices have already been made.

## Permutations: any unused item can come next

In a combination, the next item is always one *after* the last chosen one. That is how repeats like [1, 2] and [2, 1] are avoided.

In a permutation, [1, 2] and [2, 1] are different answers. So at every level, *any* item that has not been used yet can come next. The only extra state is a list of flags that
says which items are in use.

```python
--8<-- "dsa/u16_backtracking.py:permutations"
```

**The undo step now has two parts:** pop the path, and clear the flag. Forgetting the second is a common bug.

**Cost.** There are n! leaves, each copied in O(n). So the time is **O(n · n!)**. That grows extremely fast: 10! is 3,628,800. So a full permutation search only fits very small
n, about 10 or fewer.

## Repeated values: skip equal siblings

With input `[1, 2, 2]`, the subset generator of lesson 16.1 produces `[1, 2]` twice, once with each 2. That is because it treats the two 2s as different items.

The fix has two steps:

1. **Sort,** so that equal values are next to each other.
2. **At any one level of the loop, skip a value equal to the one before it.** Choosing the second 2, after you already tried the first 2 at that same level, leads to exactly the
   same subtree.

```python
--8<-- "dsa/u16_backtracking.py:subsets-dup"
```

**The condition is `i > start`, not `i > 0`.** That difference is important:

- `i > start` means "this is not the first option at this level".
- Choosing the second 2 one level *deeper*, after the first 2 was chosen, gives a different and valid subset, `[2, 2]`. The condition allows it, because at that deeper level,
  the second 2 is the first option.

The tests compare this function with all distinct subsets on 500 random inputs.

**The same idea removes duplicate *permutations*** of `[1, 1, 2]`, with a slightly different test: sort, and skip `nums[i]` when it equals `nums[i − 1]` and `nums[i − 1]` is not
currently in use. That forces equal values to be used in their sorted order. So each distinct arrangement is built exactly once.

## Constraints and pruning: N-Queens

Put n queens on an n × n chessboard so that no two attack each other: no two share a row, a column or a diagonal. Count the ways.

Trying every placement of n queens on n² squares is hopeless. Two observations make the search smaller:

1. **Each row must hold exactly one queen.** So place the queens row by row, and choose only a column each time.
2. **Check each square as soon as you consider it.** If a queen already placed attacks it, do not go any further down that branch.

**For the check:**

- The squares on one `\` diagonal all have the same value of `row − col`.
- The squares on one `/` diagonal all have the same value of `row + col`.

So three sets answer "is this square attacked?" in O(1): used columns, used `\` diagonals, and used `/` diagonals.

```python
--8<-- "dsa/u16_backtracking.py:n-queens"
```

Without pruning, even one queen per row leaves nⁿ placements to examine. The attack test cuts almost all of them off near the top of the tree. That is why LeetCode's limit of
n = 9 is quick to search.

The tests check the known counts 1, 0, 0, 2, 10, 4, 40, 92 for n = 1 to 8.

## Backtracking on a grid: word search

Given a grid of letters, decide whether a word can be traced through cells that are next to each other (up, down, left, right), without using any cell twice.

1. From each cell that matches the first letter, try to continue in all four directions.
2. To stop a path from using a cell again, mark the cell while you explore from it.
3. *Restore it afterwards,* so that other paths can still use it.

```python
--8<-- "dsa/u16_backtracking.py:word-search"
```

**The mark-then-restore step is the grid version of `path.pop()`.** If you forget to restore, cells become unavailable to later paths that should be able to use them. Then the
function answers "no" when the answer is "yes".

## The kinds of constrained search

| Kind | Examples | Method |
| --- | --- | --- |
| **Orderings** | permutations, anything that asks for "every arrangement" of a set | track used items with flags |
| **Repeated values** | any shape from lesson 16.1 or this one, when the input can contain equal values | sort, then skip equal siblings at the same level |
| **Partitioning** | cut a string or list into pieces that each satisfy a rule, such as being a palindrome or a word from a dictionary | the choice at each level is *where the next piece ends*. Palindrome Partitioning, below, is the example. |
| **Placement puzzles** | N-Queens, Sudoku, colouring a map | each level fills one slot. Fast checks (usually sets indexed by row, column, box or diagonal) prune invalid choices immediately. |
| **Paths in a grid** | word search, and other problems where a path may not visit a cell again | mark, explore, unmark |

## Spotting it in a problem

**The clear signs** are "**all permutations**", "**all arrangements**", "**all ways to partition**", and **puzzles with rules** (Sudoku, N-Queens), together with small input
sizes.

**A useful warning:** sometimes the problem asks only for the *number* of arrangements, or the *best* one, and the same subproblems keep appearing again. Then dynamic programming
(Part VI) may be much faster than listing everything.

## Worked problems

### LeetCode 40 · Combination Sum II (Medium)

Find every distinct combination of `candidates` that adds up to `target`. Each candidate can be used at most once, but the list can contain repeated values. For
`[10,1,2,7,6,1,5]` and target 8, the answers are `[1,1,6]`, `[1,2,5]`, `[1,7]` and `[2,6]`.

**This combines two ideas:**

- **From lesson 16.1:** "choose the next item" with `i + 1`, because each candidate is used once; and a `break` when a candidate is bigger than what is left.
- **From this lesson:** sort, and skip equal siblings, so that the two 1s do not produce `[1,7]` twice.

Notice that `[1,1,6]` is still found. The second 1 is skipped only as an *alternative* to the first 1 at the same level, not as the next choice after it.

```python
--8<-- "dsa/worked/l16_2.py:lc40"
```

**Cost.** The worst case is still exponential: there can be up to 2ⁿ subsets to consider. But the pruning, which depends on sorting, makes typical inputs fast.

The tests compare the function with checking every subset and removing duplicates.

### LeetCode 131 · Palindrome Partitioning (Medium)

Split a string `s` into pieces so that every piece is a palindrome. Return every such split. For `"aab"`, the answers are `["a","a","b"]` and `["aa","b"]`.

This is the partitioning shape. At each level, the choice is where the next piece ends:

1. Try every end position.
2. If the piece from the current start to that end is a palindrome, add it to the path, and continue from the end.
3. When the start reaches the end of the string, the path is a complete split.

```python
--8<-- "dsa/worked/l16_2.py:lc131"
```

**Cost.** A string of length n has n − 1 places where it could be cut. So there are up to 2ⁿ⁻¹ splits. Each palindrome check costs O(n). So the worst case is O(n · 2ⁿ). A string
of identical letters makes every split valid, and reaches that worst case.

The palindrome checks repeat a lot of work. A common improvement calculates in advance, for every pair of positions, whether the substring between them is a palindrome. That
uses dynamic programming (lesson 28.1).

The tests compare the function with trying every set of cut positions.

### LeetCode 51 · N-Queens (Hard)

Return every solution to the n-queens puzzle as a board. Each row is a string, with `Q` for the queen and `.` elsewhere. For n = 4, there are two boards.

This is the counting version from above, with one change: we build the board, instead of adding 1 at the bottom of the tree.

1. Remember which column the queen in each row was placed in, as a path.
2. When all n rows are filled, change the path into strings.

Everything else, the three sets and the undo steps, is the same.

```python
--8<-- "dsa/worked/l16_2.py:lc51"
```

**Cost.** Because of the pruning, the search explores far fewer than n! partial boards. The output contains n strings of length n for each solution.

It is rated Hard mainly because of the diagonal check. When you know the `row − col` and `row + col` method, it is a short program.

The tests compare it with a brute force that tries every permutation of columns (which already guarantees one queen per row and per column) and checks the diagonals.

## Mistakes people make

1. **Not sorting before skipping duplicates.** Equal values stay apart, so duplicates remain.
2. **Writing `i > 0` instead of `i > start`.** It loses valid answers like `[2, 2]` or `[1,1,6]`.
3. **Forgetting to undo a mark,** whether a flag, a set entry or a grid cell. Later branches then see things as taken that are not.
4. **Checking the rules only when an answer is complete.** That does exponentially more work than checking each choice as it is made.

## Practice

--8<-- "practice-16.2.md"

## Check yourself

??? question "Why does `row − col` identify a diagonal?"
    Moving one step down and right adds 1 to both the row and the column. So their difference stays the same along the diagonal.

??? question "Input [2, 2, 2]: how many distinct subsets?"
    Four: [], [2], [2, 2], [2, 2, 2].

??? question "In Palindrome Partitioning, what is the choice made at each level of the tree?"
    Where the next piece ends. Each palindromic choice of end position leads to a different branch.

## Follow-ups interviewers ask

??? question "How do you generate permutations without the 'used' list?"
    Swap each candidate into position i, recurse on i + 1, then swap it back. The items before i are the ones fixed so far.

??? question "How would you speed up N-Queens?"
    Keep sets (or bitmasks) of used columns and both diagonals (row − col and row + col). Then checking a square is O(1).

??? question "Word Search on a big board with many words?"
    Build a trie of the words, and run one search from every cell, following the trie (Word Search II, lesson 20.1). That replaces one search for each word.
<div class="done-box" data-lesson="16.2"></div>
