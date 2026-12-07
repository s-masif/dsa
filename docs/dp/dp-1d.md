# 27.3 One-dimensional DP

*Core · about 45 minutes · builds on [27.2](tabulation.md)*

**You already know** the recurrence → memo → table route.

**After this lesson you'll be able to** solve the main one-dimensional DP families: **minimum cost to reach a total**,
**number of ways**, and **can a prefix be built**, and avoid the classic counting mistake.

## Family 1: minimum to reach a total (coin change)

Fewest coins that add up to an amount. State: `need[a]` = fewest coins for amount a. The **last coin** used is one of
the coin values c, leaving amount a − c:

\[
need[a] = 1 + \min_{c \le a} need[a - c], \qquad need[0] = 0 .
\]

<div class="stepper" data-trace="coin-change"></div>

```python
--8<-- "dsa/u26_greedy_dp.py:coin-change"
```

**Time and memory:** amount × number of coins. With coins {1, 3, 4} and amount 6 the answer is 2 (3 + 3); the greedy "largest
coin first" would say 3 (lesson 26.1).

## Family 2: number of ways (and the ordering trap)

How many **combinations** of coins make the amount? Put the **coins in the outer loop**: each coin is considered once,
so {1, 2} and {2, 1} are the same combination and counted once.

```python
--8<-- "dsa/u26_greedy_dp.py:coin-ways"
```

Swapping the loops (amounts outside, coins inside) counts **ordered sequences** instead: 1 + 2 and 2 + 1 become two
ways. Both are legitimate problems (Coin Change II versus Combination Sum IV); read which one is asked.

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

## Family 3: can a prefix be built?

**Word break:** can `s` be split into dictionary words? State: `ok[i]` = the first i characters can be split. The last
word is some `s[j:i]`:

```python
--8<-- "dsa/u26_greedy_dp.py:word-break"
```

**Decode ways:** count the readings of a digit string as letters (A = 1, …, Z = 26). The last letter uses one digit
(not 0) or two digits (10–26):

```python
--8<-- "dsa/u26_greedy_dp.py:decode-ways"
```

Every function here's checked against an independent memoized recursion on random inputs.

## The questions to ask for any 1D DP

1. What does `dp[i]` mean, in one sentence?
2. What's the **last decision** that produced state i? (last coin, last word, last letter, last house)
3. What are the base cases?
4. In what order can the table be filled?

## Practice

--8<-- "practice-27.3.md"

## Quick check

??? question "Coins [2], amount 3: what does `fewest_coins` return, and why?"
    −1: no combination of 2s makes 3, so `need[3]` stays infinite.

<div class="done-box" data-lesson="27.3"></div>
