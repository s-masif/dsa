# 27.3 One-dimensional DP

*Core · about 80 minutes · builds on [26.1](greedy.md), [27.2](tabulation.md)*

With the three steps of lesson 27.1 and the table form of lesson 27.2, you can already solve a large share of dynamic programming problems.
This lesson collects the most common *one-dimensional* ones, where the state is a single number: a position in a string, or an amount of
money. They come in three families: the fewest or cheapest way to reach a total, the number of ways to reach it, and whether a prefix can
be built at all. Each family has one classic problem and several close relatives.

Along the way there's one subtle trap, about counting *combinations* versus *ordered sequences*, that catches many people. It comes down to
which loop goes on the outside, and once you see why, you'll never mix them up again.

## The question to ask: what was the last decision?

Every one-dimensional DP in this lesson is found the same way. Write down, in one sentence, what `dp[i]` means. Then ask: *what was the last
decision that produced state i?* The last coin used, the last word in the split, the last letter decoded. Each possible last decision leaves a
smaller state, and the recurrence combines them: a minimum over them, a sum over them, or "any of them". Then fix the base cases and the order
of filling.

## Family 1: the fewest to reach a total

Given coin values and an amount, what's the fewest coins that add up to it? Let `need[a]` be the fewest coins for amount a. The last coin used
is one of the coin values c, which leaves amount a − c to be made as cheaply as possible, so

\[
need[a] = 1 + \min_{c \le a} need[a - c], \qquad need[0] = 0 .
\]

<div class="stepper" data-trace="coin-change"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:coin-change"
```

The cost is the amount times the number of coins. With coins {1, 3, 4} and amount 6, the answer is 2 (3 + 3), where "largest coin first" would
say 3 (lesson 26.1). Amounts that can't be made stay at infinity and become −1 at the end. Relatives of this family include "fewest perfect squares
that add up to n" (worked below), "fewest steps to reduce n to 1", and the climbing-stairs problems.

## Family 2: the number of ways, and the ordering trap

How many *combinations* of coins make the amount? Here {1, 2} and {2, 1} are the same combination and should be counted once. Put the **coins in
the outer loop**:

```python
--8<-- "dsa/u26_greedy_dp.py:coin-ways"
```

Why does the loop order matter? With coins outside, the table is first filled using only the first coin, then updated to allow the second coin, and
so on. Every combination is therefore built with its coins in the order of the coin list, so each combination is counted exactly once.

Swap the loops, with amounts outside and coins inside, and the meaning changes: each amount looks at every possible *last* coin, so 1 + 2 and 2 + 1
are built separately and counted as two ways. That counts *ordered sequences*.

```pycon
>>> coins, amount = [1, 2], 3
>>> ways = [1] + [0] * amount
>>> for a in range(1, amount + 1):          # amounts outside: ordered sequences
...     for c in coins:
...         if c <= a:
...             ways[a] += ways[a - c]
...
>>> ways[amount]                             # 1+1+1, 1+2, 2+1
3
```

The combination version gives 2 for the same input (1+1+1 and 1+2). Both are real problems with different names (Coin Change II counts
combinations; Combination Sum IV counts sequences), so read which one is being asked before choosing the loop order.

## Family 3: can a prefix be built?

Can a string `s` be split into words from a dictionary? Let `ok[i]` mean "the first i characters can be split". The last word of such a split is
some `s[j:i]` that's in the dictionary, with `ok[j]` true for what comes before it:

```python
--8<-- "dsa/u26_greedy_dp.py:word-break"
```

The same shape counts things too. *Decode ways* counts the ways to read a string of digits as letters (A = 1, …, Z = 26). The last letter uses either
one digit, which can't be 0, or two digits forming a number from 10 to 26:

```python
--8<-- "dsa/u26_greedy_dp.py:decode-ways"
```

Every function in this lesson is checked against an independent memoized recursion or an exhaustive search on random inputs.

## Spotting it in a problem

The signals are a **total** to reach with **reusable** pieces (coins, squares, steps), a **string** to split or decode from left to right, and the
words "**fewest**", "**number of ways**", or "**can**". If the state you need is a single index or amount, it's one-dimensional. If you find you also
need to know something else, such as a second string's position or which items are still available, you're in the two-dimensional or knapsack lessons
that follow.

## Worked problems

### LeetCode 322 · Coin Change, 518 · Coin Change II, 139 · Word Break, 91 · Decode Ways

These four are the families' classic problems, and their solutions are the code above. Two details are worth saying out loud in an interview. In Coin
Change II (518), the coins go in the outer loop because the problem counts combinations. In Decode Ways (91), a `"0"` can't be read on its own, so strings
like `"06"` or `"100"` have fewer readings than their length suggests, and `"0"` alone has none. The tests check all four against independent brute forces:
memoized recursion for 322, trying every count of every coin for 518, recursive splitting for 139, and recursive decoding for 91.

### LeetCode 377 · Combination Sum IV (Medium)

Given distinct positive numbers `nums` and a `target`, count the ordered sequences of numbers from `nums` (with repetition) that add up to `target`. Despite
its name, it counts *sequences*: for `nums = [1,2,3]` and target 4, the answer is 7, because 1+1+2, 1+2+1 and 2+1+1 are all counted separately.

So this is the ordered version of family 2. `ways[t]` is the number of sequences adding up to t, and the last number of a sequence is some x in `nums`, leaving
t − x before it. Totals go in the outer loop and numbers inside.

```python
--8<-- "dsa/worked/l27_3.py:lc377"
```

O(target × len(nums)) time and O(target) memory. `ways[0] = 1` stands for the empty sequence, which is what makes a sequence of a single number count once.
(LeetCode promises the answer fits in a 32-bit integer, but intermediate values for totals that aren't needed can be larger; Python doesn't mind, but in other
languages that's a trap.) The tests compare it with a plain recursion over the last number chosen.

### LeetCode 279 · Perfect Squares (Medium)

Return the fewest perfect squares (1, 4, 9, 16, …) that add up to n. For 12 the answer is 3 (4 + 4 + 4); for 13 it's 2 (4 + 9).

This is family 1, Coin Change, with the squares up to n as the coins. `fewest[t]` is the fewest squares adding up to t, and the last square used is some k²
no larger than t. Since n ones always work, n is a safe starting value for each entry.

```python
--8<-- "dsa/worked/l27_3.py:lc279"
```

There are about √n squares, so the time is O(n √n), with O(n) memory. A beautiful piece of number theory, Lagrange's four-square theorem, says the answer is
never more than 4, and a further result tells you exactly when it's 4, which gives an O(√n) solution. Worth knowing as a curiosity; the DP is what interviews
expect. The tests compare it with trying every multiset of squares, in increasing size.

## Mistakes people make

Counting ordered sequences when the problem asks for combinations, or the reverse, gives answers that are too large or too small; check which loop is outside.
Forgetting `ways[0] = 1` makes every count 0. Leaving unreachable amounts at infinity and returning that instead of −1 fails Coin Change. In Decode Ways,
treating `"0"` as a letter, or allowing two-digit codes like `"27"`, overcounts. And in Word Break, checking only dictionary words that start at position 0,
instead of every possible last word, misses splits.

## Practice

--8<-- "practice-27.3.md"

## Check yourself

??? question "Coins [2], amount 3: what does `fewest_coins` return, and why?"
    −1: no combination of 2s makes 3, so `need[3]` stays infinite.

??? question "Which loop goes outside to count combinations of coins, and why?"
    The coins. Each coin is then added to the table once, so every combination is built with its coins in list order and counted once.

??? question "How many ways are there to decode '226'?"
    Three: 2-2-6 (BBF), 22-6 (VF) and 2-26 (BZ).

## Follow-ups interviewers ask

??? question "Coin Change: why not take the largest coin first?"
    Greedy fails for some coin systems. With coins 1, 3, 4 and amount 6, greedy takes 4 + 1 + 1 (three coins) while 3 + 3 uses two.

??? question "Word Break for a very large dictionary of short words?"
    Only try word lengths that exist in the dictionary, up to the longest word, instead of every possible split point. A trie of the words also works.

??? question "Decode Ways if the string is extremely long?"
    Each step uses only the last two results, so keep two variables: O(n) time and O(1) memory.
<div class="done-box" data-lesson="27.3"></div>
