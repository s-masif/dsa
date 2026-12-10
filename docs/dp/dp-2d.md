# 28.1 Two-dimensional DP

*Core · about 90 minutes · builds on [27.2](tabulation.md), [27.3](dp-1d.md)*

Some problems can't be described by a single number. To know where you stand on a grid, you need a row *and* a column. To compare two
strings, you need a position in each. When the state needs two indices, the table becomes two-dimensional, and the recurrence looks at
neighbouring cells: the one above, the one to the left, the one diagonally above and to the left.

That might sound like a big step up, but nothing new is needed. The three steps of lesson 27.1 still apply, and the question "what was the
last decision?" still finds the recurrence. This lesson covers the three big families of two-dimensional DP: paths on a grid, comparisons of
two strings, and properties of every substring of one string. Between them they account for a large share of the DP problems you'll meet.

## Grids: paths that move right or down

Count the paths from the top-left corner to the bottom-right, moving only right or down, around blocked cells. The last move into cell
(r, c) came either from above or from the left, so the number of paths into it is the number into the cell above plus the number into the
cell on the left:

```python
--8<-- "dsa/u26_greedy_dp.py:grid-paths"
```

Blocked cells stay at 0, which automatically stops paths from passing through them. Filling row by row, left to right, guarantees that the cell
above and the cell to the left are ready when they're needed. The *minimum path sum* version is the same table with "the cheaper of the two"
instead of "the sum of the two", and with the cell's own cost added.

## Two strings: one index into each

The *longest common subsequence* (LCS) of two strings is the longest sequence of characters that appears in both, in the same order but not
necessarily next to each other. For `"abcde"` and `"ace"` it's `"ace"`, of length 3.

Let `L[i][j]` be the length of the LCS of the first i characters of a and the first j characters of b. Look at the *last* characters of those two
prefixes. If they're equal, they can end the common subsequence, and the rest is the LCS of the two shorter prefixes: `L[i−1][j−1] + 1`. If they're
different, at least one of them isn't in the common subsequence, so drop one or the other and keep the better result: `max(L[i−1][j], L[i][j−1])`.

<div class="stepper" data-trace="lcs-table"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:lcs"
```

Row 0 and column 0 stand for empty prefixes, whose LCS is 0, so the table has one extra row and column. The cost is **O(len(a) × len(b))** time and
memory.

*Edit distance* is the fewest single-character insertions, deletions and replacements that turn one string into the other. It's the same table shape.
If the last characters are equal, they cost nothing, and the answer comes from the diagonal. If not, try each operation on the last character, each
costing 1 plus the answer for a smaller pair of prefixes: delete it (one step up), insert the other string's last character (one step left), or replace
it (one step diagonally).

```python
--8<-- "dsa/u26_greedy_dp.py:edit-distance"
```

Both functions are checked against brute force, all common subsequences or a memoized recursion, on random strings, and against the independent
implementations in TheAlgorithms.

## Saving space

Each row of these tables depends only on the row above it and the current row, so two rows, O(len(b)) memory, are enough, and with care one row does it.
Unique Paths and Interleaving String below use a single row. Write the full table first, get it right, and only then shrink it if you're asked to.

## The kinds of two-dimensional DP

**Grid paths.** Count paths, minimise or maximise their cost, with or without obstacles. The state is a cell, and the last move came from a neighbour.

**Two sequences.** LCS, edit distance, interleaving, counting how many times one string appears as a subsequence of another. The state is a prefix of each,
and the recurrence looks at the last characters.

**Every substring of one string.** Palindromic substrings and the longest palindromic substring. The state is a substring, `s[i..j]`, and its answer comes
from the shorter substring inside it, `s[i+1..j−1]`. Because the inside must be computed first, the table is filled from shorter substrings to longer ones,
which usually means `i` going downwards. These are also called *interval* DPs, and lesson 29.1 takes them further.

## Spotting it in a problem

Look for **two strings** compared character by character ("**common**", "**edit**", "**transform**", "**interleave**", "**subsequence of**"), **grids** with
moves restricted to right and down, and questions about **substrings** of one string, especially palindromes. If you need two indices to say where you are,
it's two-dimensional.

## Worked problems

### LeetCode 63, 1143 and 72 · Unique Paths II, Longest Common Subsequence, Edit Distance

These three are the code above. For Unique Paths II (63), note that a blocked starting cell means there are no paths at all, which the code handles because
the start is only set to 1 when it isn't blocked. For LCS (1143) and Edit Distance (72), rehearse the "look at the last characters" argument, because it's the
same argument in every two-string problem. The tests compare them with trying every route, every common subsequence, and a memoized recursion.

### LeetCode 62 · Unique Paths (Medium)

Count the paths from the top-left to the bottom-right of an m × n grid, moving only right or down. There are no obstacles.

It's the grid-paths table without blocked cells, and it shrinks to one row. The top row is all 1s, since the only way along it is to keep moving right. Then each
new row updates the same list from left to right: `row[c]` still holds the value from the row above (paths arriving from above), and `row[c − 1]` has already been
updated for the current row (paths arriving from the left).

```python
--8<-- "dsa/worked/l28_1.py:lc62"
```

O(m × n) time and O(n) memory. There's also a formula: every path consists of m − 1 moves down and n − 1 moves right in some order, so the count is the binomial
coefficient C(m + n − 2, m − 1). That's what the tests compare with, and it's a nice thing to mention, but the DP is what generalises to obstacles and costs.

### LeetCode 64 · Minimum Path Sum (Medium)

Each cell of a grid has a non-negative cost. Find the cheapest path from the top-left to the bottom-right, moving only right or down, where a path's cost is the sum
of the cells it visits.

Same table, with a minimum instead of a sum. The cheapest way into cell (r, c) is its own cost plus the cheaper of the best ways into the cell above and the cell on
the left. Cells in the top row or left column have only one neighbour to come from, which the code handles by treating the missing side as infinitely expensive.

```python
--8<-- "dsa/worked/l28_1.py:lc64"
```

O(rows × cols) time. The tests compare it with trying every right-and-down route. Note that this only works because moves are restricted to right and down. If you
could move in all four directions, the table would have no valid fill order, and you'd need Dijkstra (lesson 24.1).

### LeetCode 647 · Palindromic Substrings (Medium)

Count the substrings of `s` that are palindromes, counting each position separately. `"aaa"` has six: three `"a"`s, two `"aa"`s and one `"aaa"`.

The state is a substring `s[i..j]`. It's a palindrome when its two end characters match and the part in between is a palindrome, or there is no part in between
(substrings of length 1 or 2). That inner part is a shorter substring starting one position later, so if `i` goes from right to left, `pal[i + 1][j − 1]` is always
ready when needed.

```python
--8<-- "dsa/worked/l28_1.py:lc647"
```

O(n²) time and memory. The *expand around centre* method of the next problem counts them in O(n²) time with O(1) memory: for each of the 2n − 1 centres, expand while
the ends match, and add one for each step. The tests compare the function with checking every substring directly.

### LeetCode 5 · Longest Palindromic Substring (Medium)

Return the longest substring of `s` that is a palindrome. For `"babad"`, either `"bab"` or `"aba"` is accepted.

The table from the previous problem works: record the longest `pal[i][j]` that's true. But this problem has a neater solution that's worth knowing. Every palindrome
has a centre, either on a letter (odd length) or between two letters (even length), so there are 2n − 1 possible centres. From each one, expand outwards while the two
ends match. The longest expansion found anywhere is the answer.

```python
--8<-- "dsa/worked/l28_1.py:lc5"
```

Each expansion is O(n) at worst, so the total is O(n²) time, but only O(1) extra memory. The two formulas `centre // 2` and `(centre + 1) // 2` give the same position for
even centres (a letter) and neighbouring positions for odd ones (a gap). An O(n) method, Manacher's algorithm, exists, but it's rarely expected. Since several answers can
be right, the tests check that the answer is a substring, is a palindrome, and is as long as the longest palindrome found by checking every substring.

### LeetCode 97 · Interleaving String (Medium)

Can `s3` be formed by interleaving `s1` and `s2`, taking all their characters and keeping each string's own order? `"aadbbcbcac"` is an interleaving of `"aabcc"` and
`"dbbca"`.

The state is how many characters of each string have been used: i from `s1` and j from `s2`, which together make the first i + j characters of `s3`. The last character
of that prefix came either from `s1` (then `s1[i − 1]` must match it, and the state before was (i − 1, j)) or from `s2` (then `s2[j − 1]` must match, and the state before
was (i, j − 1)). Like Unique Paths, each entry depends on the one above and the one to the left, so one row is enough.

```python
--8<-- "dsa/worked/l28_1.py:lc97"
```

O(len(s1) × len(s2)) time and O(len(s2)) memory, which is what LeetCode's follow-up asks for. The first check, on the lengths, is easy to forget, and without it the table can
report true for an `s3` with extra characters. A greedy approach that always takes from whichever string matches fails when both match, which is why this needs DP. The tests
compare it with trying every way of choosing which positions of `s3` came from `s1`.

### LeetCode 115 · Distinct Subsequences (Hard)

Count the number of distinct ways `t` appears as a subsequence of `s`, where two ways differ if they use different positions of `s`. For `s = "rabbbit"` and `t = "rabbit"`
there are 3, one for each `b` that can be left out.

The two-string state is (letters of s read, letters of t matched). When the next letter of `s` is read, each way of forming `t[:j]` stays a way (we don't use this letter), and
if the letter equals `t[j − 1]`, every way of forming `t[:j − 1]` becomes a way of forming `t[:j]` (we use it). That's the update `ways[j] += ways[j − 1]`, done for all j. It's
the knapsack trick of lesson 28.2: going through j from right to left uses each letter of `s` at most once per position, because `ways[j − 1]` still holds its value from before
this letter.

```python
--8<-- "dsa/worked/l28_1.py:lc115"
```

O(len(s) × len(t)) time and O(len(t)) memory. `ways[0] = 1` says the empty string can be formed in exactly one way, by choosing nothing. The tests compare it with trying every
choice of `len(t)` positions in `s`.

## Mistakes people make

Forgetting the extra row and column for empty prefixes forces special cases for the first character. Filling a substring table in the wrong direction reads inner substrings that
haven't been computed. In the one-row versions, updating in the wrong direction overwrites values that are still needed (or reuses one letter twice). Forgetting length checks, as in
Interleaving String, accepts wrong inputs. And grid DPs only work when moves go in a fixed direction; with free movement, you need a shortest-path algorithm.

## Practice

--8<-- "practice-28.1.md"

## Check yourself

??? question "What's L[i][0] for every i, and why?"
    0: the second string's prefix is empty, so nothing can be common.

??? question "In Palindromic Substrings, why does i go from right to left?"
    `pal[i][j]` needs `pal[i + 1][j − 1]`, which starts one position later, so rows for larger i must be filled first.

??? question "How many centres does a string of length n have for the expand-around-centre method?"
    2n − 1: one on each of the n letters and one in each of the n − 1 gaps.

## Follow-ups interviewers ask

??? question "Can Edit Distance use less memory than the full table?"
    Yes: each row needs only the row above, so keep two rows (or one row plus a saved diagonal value). O(min(m, n)) memory.

??? question "How do you print the longest common subsequence itself?"
    Fill the full table, then walk back from the bottom-right corner: when the characters match, take it and go diagonally; otherwise move toward the
    larger neighbour.

??? question "Longest Palindromic Substring: DP or expand around centres?"
    Both are O(n²) time, but expanding from each of the 2n − 1 centres needs only O(1) memory, so it's usually the better interview answer.
<div class="done-box" data-lesson="28.1"></div>
