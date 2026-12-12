# 28.1 Two-dimensional DP

*Core · about 90 minutes · builds on [27.2](tabulation.md), [27.3](dp-1d.md)*

Some problems cannot be described by a single number:

- To know where you are on a grid, you need a row *and* a column.
- To compare two strings, you need a position in each.

When the state needs two indices, the table becomes two-dimensional. The recurrence looks at neighbouring cells: the one above, the one to the left, and the one diagonally above
and to the left.

That might sound like a big step up, but nothing new is needed. The three steps of lesson 27.1 still apply, and the question "what was the last decision?" still finds the
recurrence.

This lesson covers the three big families of two-dimensional DP:

1. paths on a grid;
2. comparisons of two strings;
3. properties of every substring of one string.

Between them, they cover many of the DP problems that you will meet.

## Grids: paths that move right or down

Count the paths from the top-left corner to the bottom-right, moving only right or down, around blocked cells.

The last move into cell (r, c) came either from above or from the left. So the number of paths into it is the number into the cell above, plus the number into the cell on the left:

```python
--8<-- "dsa/u26_greedy_dp.py:grid-paths"
```

What each part does:

- **Blocked cells stay at 0.** That automatically stops paths from passing through them.
- **Filling row by row, left to right,** guarantees that the cell above and the cell to the left are ready when they are needed.

The *minimum path sum* version is the same table, with "the cheaper of the two" instead of "the sum of the two", and with the cell's own cost added.

## Two strings: one index into each

The *longest common subsequence* (LCS) of two strings is the longest sequence of characters that appears in both, in the same order, but not necessarily next to each other. For
`"abcde"` and `"ace"`, it is `"ace"`, of length 3.

Let `L[i][j]` be the length of the LCS of the first i characters of a and the first j characters of b. Look at the *last* characters of those two prefixes:

- **They are equal:** they can end the common subsequence. The rest is the LCS of the two shorter prefixes: `L[i−1][j−1] + 1`.
- **They are different:** at least one of them is not in the common subsequence. So drop one or the other, and keep the better result: `max(L[i−1][j], L[i][j−1])`.

<div class="stepper" data-trace="lcs-table"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:lcs"
```

**Row 0 and column 0 stand for empty prefixes,** whose LCS is 0. So the table has one extra row and column.

**Cost.** **O(len(a) × len(b))** time and memory.

### Edit distance

*Edit distance* is the smallest number of single-character insertions, deletions and replacements that change one string into the other. It has the same table shape:

- **The last characters are equal:** they cost nothing, and the answer comes from the diagonal.
- **They are not equal:** try each operation on the last character. Each costs 1, plus the answer for a smaller pair of prefixes:

| Operation | Where the rest of the answer comes from |
| --- | --- |
| delete it | one step up |
| insert the other string's last character | one step left |
| replace it | one step diagonally |

```python
--8<-- "dsa/u26_greedy_dp.py:edit-distance"
```

Both functions are checked against brute force (all common subsequences, or a memoized recursion) on random strings, and against the independent implementations in TheAlgorithms.

## Saving space

Each row of these tables depends only on the row above it and the current row. So two rows, O(len(b)) memory, are enough. With care, one row does it. Unique Paths and Interleaving
String, below, use a single row.

Write the full table first, and get it correct. Only then shrink it, if you are asked to.

## The kinds of two-dimensional DP

**Grid paths.** Count paths, or make their cost as small or as large as possible, with or without obstacles. The state is a cell. The last move came from a neighbour.

**Two sequences.** LCS, edit distance, interleaving, counting how many times one string appears as a subsequence of another. The state is a prefix of each. The recurrence looks at the last
characters.

**Every substring of one string.** Palindromic substrings, and the longest palindromic substring.

- The state is a substring, `s[i..j]`. Its answer comes from the shorter substring inside it, `s[i+1..j−1]`.
- The inside must be calculated first. So the table is filled from shorter substrings to longer ones. That usually means `i` going downwards.

These are also called *interval* DPs. Lesson 29.1 takes them further.

## Spotting it in a problem

**Look for:**

- **two strings** compared character by character ("**common**", "**edit**", "**transform**", "**interleave**", "**subsequence of**");
- **grids** with moves restricted to right and down;
- questions about **substrings** of one string, especially palindromes.

If you need two indices to say where you are, it is two-dimensional.

## Worked problems

### LeetCode 63, 1143 and 72 · Unique Paths II, Longest Common Subsequence, Edit Distance

These three are the code above.

- **For Unique Paths II (63),** note that a blocked starting cell means that there are no paths at all. The code handles that, because the start is only set to 1 when it is not blocked.
- **For LCS (1143) and Edit Distance (72),** practise the "look at the last characters" argument. It is the same argument in every two-string problem.

The tests compare them with trying every route, every common subsequence, and a memoized recursion.

### LeetCode 62 · Unique Paths (Medium)

Count the paths from the top-left to the bottom-right of an m × n grid, moving only right or down. There are no obstacles.

It is the grid-paths table without blocked cells, and it shrinks to one row:

1. The top row is all 1s, because the only way along it is to keep moving right.
2. Then each new row updates the same list, from left to right:
    - `row[c]` still holds the value from the row above (paths arriving from above);
    - `row[c − 1]` has already been updated for the current row (paths arriving from the left).

```python
--8<-- "dsa/worked/l28_1.py:lc62"
```

**Cost.** O(m × n) time and O(n) memory.

**There is also a formula.** Every path has m − 1 moves down and n − 1 moves right, in some order. So the count is the binomial coefficient C(m + n − 2, m − 1). The tests compare with that. It is
a good thing to mention, but the DP is what extends to obstacles and costs.

### LeetCode 64 · Minimum Path Sum (Medium)

Each cell of a grid has a non-negative cost. Find the cheapest path from the top-left to the bottom-right, moving only right or down. A path's cost is the sum of the cells that it visits.

**The same table, with a minimum instead of a sum.** The cheapest way into cell (r, c) is its own cost, plus the cheaper of the best ways into the cell above and the cell on the left.

Cells in the top row or left column have only one neighbour to come from. The code handles that by treating the missing side as infinitely expensive.

```python
--8<-- "dsa/worked/l28_1.py:lc64"
```

**Cost.** O(rows × cols) time.

The tests compare it with trying every right-and-down route.

**Note:** this only works because moves are restricted to right and down. If you could move in all four directions, the table would have no valid fill order. You would need Dijkstra (lesson
24.1).

### LeetCode 647 · Palindromic Substrings (Medium)

Count the substrings of `s` that are palindromes, counting each position separately. `"aaa"` has six: three `"a"`s, two `"aa"`s and one `"aaa"`.

**The state is a substring `s[i..j]`.** It is a palindrome when:

- its two end characters match; and
- the part between them is a palindrome, or there is no part between them (substrings of length 1 or 2).

That inner part is a shorter substring that starts one position later. So if `i` goes from right to left, `pal[i + 1][j − 1]` is always ready when needed.

```python
--8<-- "dsa/worked/l28_1.py:lc647"
```

**Cost.** O(n²) time and memory.

The *expand around centre* method of the next problem counts them in O(n²) time with O(1) memory: for each of the 2n − 1 centres, expand while the ends match, and add one for each step.

The tests compare the function with checking every substring directly.

### LeetCode 5 · Longest Palindromic Substring (Medium)

Return the longest substring of `s` that is a palindrome. For `"babad"`, either `"bab"` or `"aba"` is accepted.

The table from the previous problem works: record the longest `pal[i][j]` that is true. But this problem has a neater solution that is worth knowing:

1. Every palindrome has a centre: either on a letter (odd length), or between two letters (even length). So there are 2n − 1 possible centres.
2. From each one, expand outwards while the two ends match.
3. The longest expansion found anywhere is the answer.

```python
--8<-- "dsa/worked/l28_1.py:lc5"
```

**Cost.** Each expansion is O(n) at worst. So the total is O(n²) time, but only O(1) extra memory.

**The two formulas `centre // 2` and `(centre + 1) // 2`** give the same position for even centres (a letter), and neighbouring positions for odd ones (a gap).

An O(n) method, Manacher's algorithm, exists, but it is rarely expected.

Several answers can be correct. So the tests check that the answer is a substring, is a palindrome, and is as long as the longest palindrome found by checking every substring.

### LeetCode 97 · Interleaving String (Medium)

Can `s3` be formed by interleaving `s1` and `s2`, taking all their characters and keeping each string's own order? `"aadbbcbcac"` is an interleaving of `"aabcc"` and `"dbbca"`.

**The state is how many characters of each string have been used:** i from `s1` and j from `s2`. Together, they make the first i + j characters of `s3`.

The last character of that prefix came from one of two places:

- **from `s1`:** then `s1[i − 1]` must match it, and the state before was (i − 1, j);
- **from `s2`:** then `s2[j − 1]` must match, and the state before was (i, j − 1).

Like Unique Paths, each entry depends on the one above and the one to the left. So one row is enough.

```python
--8<-- "dsa/worked/l28_1.py:lc97"
```

**Cost.** O(len(s1) × len(s2)) time and O(len(s2)) memory. That is what LeetCode's follow-up asks for.

**The first check, on the lengths, is easy to forget.** Without it, the table can report true for an `s3` with extra characters.

**Why this needs DP:** a greedy method that always takes from whichever string matches fails when both match.

The tests compare it with trying every way of choosing which positions of `s3` came from `s1`.

### LeetCode 115 · Distinct Subsequences (Hard)

Count the number of distinct ways in which `t` appears as a subsequence of `s`. Two ways differ if they use different positions of `s`. For `s = "rabbbit"` and `t = "rabbit"`, there are 3: one for
each `b` that can be left out.

**The two-string state is (letters of s read, letters of t matched).** When the next letter of `s` is read:

- each way of forming `t[:j]` stays a way (we do not use this letter);
- if the letter equals `t[j − 1]`, every way of forming `t[:j − 1]` becomes a way of forming `t[:j]` (we use it).

That is the update `ways[j] += ways[j − 1]`, done for all j.

**It is the knapsack method of lesson 28.2.** Going through j from right to left uses each letter of `s` at most once for each position, because `ways[j − 1]` still holds its value from before this
letter.

```python
--8<-- "dsa/worked/l28_1.py:lc115"
```

**Cost.** O(len(s) × len(t)) time and O(len(t)) memory.

**`ways[0] = 1`** says that the empty string can be formed in exactly one way: by choosing nothing.

The tests compare it with trying every choice of `len(t)` positions in `s`.

## Mistakes people make

1. **Forgetting the extra row and column for empty prefixes.** It forces special cases for the first character.
2. **Filling a substring table in the wrong direction.** It reads inner substrings that have not been calculated.
3. **In the one-row versions, updating in the wrong direction.** It overwrites values that are still needed (or uses one letter twice).
4. **Forgetting length checks,** as in Interleaving String. It accepts wrong inputs.
5. **Using a grid DP with free movement.** Grid DPs only work when moves go in a fixed direction. With free movement, you need a shortest-path algorithm.

## Practice

--8<-- "practice-28.1.md"

## Check yourself

??? question "What's L[i][0] for every i, and why?"
    0. The second string's prefix is empty, so nothing can be common.

??? question "In Palindromic Substrings, why does i go from right to left?"
    `pal[i][j]` needs `pal[i + 1][j − 1]`, which starts one position later. So rows for larger i must be filled first.

??? question "How many centres does a string of length n have for the expand-around-centre method?"
    2n − 1: one on each of the n letters, and one in each of the n − 1 gaps.

## Follow-ups interviewers ask

??? question "Can Edit Distance use less memory than the full table?"
    Yes. Each row needs only the row above. So keep two rows (or one row plus a saved diagonal value): O(min(m, n)) memory.

??? question "How do you print the longest common subsequence itself?"
    Fill the full table. Then walk back from the bottom-right corner. When the characters match, take the character and go diagonally. Otherwise, move towards the larger
    neighbour.

??? question "Longest Palindromic Substring: DP or expand around centres?"
    Both are O(n²) time. But expanding from each of the 2n − 1 centres needs only O(1) memory. So it is usually the better interview answer.
<div class="done-box" data-lesson="28.1"></div>
