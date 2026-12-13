# 27.3 One-dimensional DP

*Core · about 80 minutes · builds on [26.1](greedy.md), [27.2](tabulation.md)*

With the three steps of lesson 27.1, and the table form of lesson 27.2, you can already solve many dynamic programming problems. This lesson collects the most common
*one-dimensional* ones. In these, the state is a single number: a position in a string, or an amount of money.

They come in three families. Each family has one classic problem and several close relatives:

| Family | Question |
| --- | --- |
| 1 | the fewest or cheapest way to reach a total |
| 2 | the number of ways to reach it |
| 3 | whether a prefix can be built at all |

On the way, there is one subtle trap: counting *combinations* versus counting *ordered sequences*. Many people fall into it. It depends on which loop is on the outside. When you
see why, you will never mix them up again.

## The question to ask: what was the last decision?

Every one-dimensional DP in this lesson is found in the same way:

1. Write down, in one sentence, what `dp[i]` means.
2. Ask: *what was the last decision that produced state i?* The last coin used, the last word in the split, the last letter decoded.
3. Each possible last decision leaves a smaller state. The recurrence combines them: a minimum over them, a sum over them, or "any of them".
4. Then fix the base cases and the order of filling.

## Family 1: the fewest to reach a total

Given coin values and an amount, what is the smallest number of coins that add up to it?

Let `need[a]` be the fewest coins for amount a. The last coin used is one of the coin values c. That leaves amount a − c, to be made as cheaply as possible. So

\[
need[a] = 1 + \min_{c \le a} need[a - c], \qquad need[0] = 0 .
\]

<div class="stepper" data-trace="coin-change"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:coin-change"
```

**Cost.** The amount times the number of coins.

**What the code shows:**

- With coins {1, 3, 4} and amount 6, the answer is 2 (3 + 3). "Largest coin first" would say 3 (lesson 26.1).
- Amounts that cannot be made stay at infinity, and become −1 at the end.

Relatives of this family include "fewest perfect squares that add up to n" (worked below), "fewest steps to reduce n to 1", and the climbing-stairs problems.

## Family 2: the number of ways, and the ordering trap

How many *combinations* of coins make the amount? Here, {1, 2} and {2, 1} are the same combination, and should be counted once. Put the **coins in the outer loop**:

```python
--8<-- "dsa/u26_greedy_dp.py:coin-ways"
```

**Why does the loop order matter?** With coins outside:

1. The table is first filled using only the first coin.
2. Then it is updated to allow the second coin, and so on.
3. So every combination is built with its coins in the order of the coin list. Each combination is counted exactly once.

**Swap the loops,** with amounts outside and coins inside, and the meaning changes. Each amount looks at every possible *last* coin. So 1 + 2 and 2 + 1 are built separately, and
counted as two ways. That counts *ordered sequences*.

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

The combination version gives 2 for the same input (1+1+1 and 1+2).

Both are real problems, with different names:

- Coin Change II counts combinations;
- Combination Sum IV counts sequences.

So read which one is being asked before you choose the loop order.

## Family 3: can a prefix be built?

Can a string `s` be split into words from a dictionary? Let `ok[i]` mean "the first i characters can be split". The last word of such a split is some `s[j:i]` that is in the
dictionary, with `ok[j]` true for what comes before it:

```python
--8<-- "dsa/u26_greedy_dp.py:word-break"
```

**The same shape counts things too.** *Decode ways* counts the ways to read a string of digits as letters (A = 1, …, Z = 26). The last letter uses either:

- one digit, which cannot be 0; or
- two digits that form a number from 10 to 26.

```python
--8<-- "dsa/u26_greedy_dp.py:decode-ways"
```

Every function in this lesson is checked against an independent memoized recursion, or an exhaustive search, on random inputs.

## Spotting it in a problem

**The signs are:**

- a **total** to reach with **reusable** pieces (coins, squares, steps);
- a **string** to split or decode from left to right;
- the words "**fewest**", "**number of ways**", or "**can**".

If the state that you need is a single index or amount, it is one-dimensional. If you find that you also need to know something else, such as a second string's position or which
items are still available, you are in the two-dimensional or knapsack lessons that follow.

## Worked problems

### LeetCode 322 · Coin Change, 518 · Coin Change II, 139 · Word Break, 91 · Decode Ways

These four are the families' classic problems. Their solutions are the code above.

Two details are worth saying aloud in an interview:

- **In Coin Change II (518),** the coins go in the outer loop, because the problem counts combinations.
- **In Decode Ways (91),** a `"0"` cannot be read on its own. So strings like `"06"` or `"100"` have fewer readings than their length suggests, and `"0"` alone has none.

The tests check all four against independent brute forces:

- memoized recursion, for 322;
- trying every count of every coin, for 518;
- recursive splitting, for 139;
- recursive decoding, for 91.

### LeetCode 377 · Combination Sum IV (Medium)

Given different positive numbers `nums` and a `target`, count the ordered sequences of numbers from `nums` (with repetition) that add up to `target`.

**Despite its name, it counts *sequences*.** For `nums = [1,2,3]` and target 4, the answer is 7, because 1+1+2, 1+2+1 and 2+1+1 are all counted separately.

So this is the ordered version of family 2:

- `ways[t]` is the number of sequences that add up to t.
- The last number of a sequence is some x in `nums`, which leaves t − x before it.
- Totals go in the outer loop, and numbers inside.

```python
--8<-- "dsa/worked/l27_3.py:lc377"
```

**Cost.** O(target × len(nums)) time and O(target) memory.

**`ways[0] = 1` stands for the empty sequence.** That is what makes a sequence of a single number count once.

**A trap in other languages.** LeetCode promises that the answer fits in a 32-bit integer. But intermediate values for totals that are not needed can be larger. Python does not mind,
but in other languages that is a trap.

The tests compare it with a plain recursion over the last number chosen.

### LeetCode 279 · Perfect Squares (Medium)

Return the smallest number of perfect squares (1, 4, 9, 16, …) that add up to n. For 12, the answer is 3 (4 + 4 + 4). For 13, it is 2 (4 + 9).

This is family 1, Coin Change, with the squares up to n as the coins:

- `fewest[t]` is the fewest squares that add up to t.
- The last square used is some k², no larger than t.
- n ones always work. So n is a safe starting value for each entry.

```python
--8<-- "dsa/worked/l27_3.py:lc279"
```

**Cost.** There are about √n squares. So the time is O(n √n), with O(n) memory.

**A beautiful piece of number theory:** Lagrange's four-square theorem says that the answer is never more than 4. A further result tells you exactly when it is 4. That gives an O(√n)
solution. It is worth knowing as a curiosity, but the DP is what interviews expect.

The tests compare it with trying every multiset of squares, in increasing size.

## Mistakes people make

1. **Counting ordered sequences when the problem asks for combinations, or the reverse.** The answers are too large or too small. Check which loop is outside.
2. **Forgetting `ways[0] = 1`.** It makes every count 0.
3. **Leaving unreachable amounts at infinity, and returning that instead of −1.** It fails Coin Change.
4. **In Decode Ways, treating `"0"` as a letter, or allowing two-digit codes like `"27"`.** It counts too many.
5. **In Word Break, checking only dictionary words that start at position 0,** instead of every possible last word. It misses splits.

## Practice

--8<-- "practice-27.3.md"

## Check yourself

??? question "Coins [2], amount 3: what does `fewest_coins` return, and why?"
    −1. No combination of 2s makes 3, so `need[3]` stays infinite.

??? question "Which loop goes outside to count combinations of coins, and why?"
    The coins. Each coin is then added to the table once. So every combination is built with its coins in list order, and counted once.

??? question "How many ways are there to decode '226'?"
    Three: 2-2-6 (BBF), 22-6 (VF) and 2-26 (BZ).

## Follow-ups interviewers ask

??? question "Coin Change: why not take the largest coin first?"
    Greedy fails for some coin systems. With coins 1, 3, 4 and amount 6, greedy takes 4 + 1 + 1 (three coins), while 3 + 3 uses two.

??? question "Word Break for a very large dictionary of short words?"
    Only try word lengths that exist in the dictionary, up to the longest word, instead of every possible split point. A trie of the words also works.

??? question "Decode Ways if the string is extremely long?"
    Each step uses only the last two results. So keep two variables: O(n) time and O(1) memory.
<div class="done-box" data-lesson="27.3"></div>
