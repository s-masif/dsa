# 27.1 From recursion to memoization

*Core · about 35 minutes · builds on [14.2](../recursion/recursion-trees.md), [5.1](../core/hash-maps.md)*

**You already know** that naive Fibonacci repeats subproblems and that caching fixes it.

**After this lesson you'll be able to** turn an optimisation or counting problem into a recursive definition over
**states**, and make it fast with memoization. This is the first, and most important, step of dynamic programming.

## The problem

**House robber:** houses in a row hold amounts of money; you can't take from two neighbouring houses. What's the most
you can take? Greedy fails: for `[2, 7, 9, 3, 1]`, taking the largest first (9) blocks 7, and the best answer is
2 + 9 + 1 = 12.

## Step 1: define a state

A **state** is a small description of "the rest of the problem". Here: `best(i)` = the most money obtainable from
houses i, i + 1, …, n − 1.

## Step 2: write the choice as a recurrence

At house i there are only two options:

- **skip it:** get `best(i + 1)`;
- **take it:** get `houses[i] + best(i + 2)` (house i + 1 is then forbidden).

\[
best(i) = \max\big(best(i+1),\; houses[i] + best(i+2)\big), \qquad best(i) = 0 \text{ for } i \ge n .
\]

```python
--8<-- "dsa/u26_greedy_dp.py:rob-brute"
```

Correct, but its recursion tree is Fibonacci-shaped: exponential.

## Step 3: memoize

There are only n + 2 different states. Cache them:

```python
--8<-- "dsa/u26_greedy_dp.py:rob-memo"
```

**Cost = number of states × work per state = O(n) × O(1) = O(n).** This "states × transitions" formula is how you
analyse every DP.

## When does DP apply?

1. **Optimal substructure:** the best answer is built from best answers to smaller states (the max above).
2. **Overlapping subproblems:** the same states are reached many times (otherwise caching doesn't help; merge sort
   has optimal substructure but no overlap).

Typical wording: "**maximum / minimum** …", "**number of ways** …", "**is it possible** …", with choices at each step
that affect later choices.

## Defining good states: the key skill

Ask: **what do I need to know about the past to decide the rest optimally?** Include exactly that, nothing more.

- House robber: only the current index (the "no neighbours" rule is handled by jumping to i + 2).
- Stock with cooldown: the index **and** whether you hold a share (lesson 29.1).
- Two strings: an index into each (lesson 28.1).

Too little in the state gives wrong answers; too much makes too many states.

## Practice

--8<-- "practice-27.1.md"

## Quick check

??? question "How many states and how much work per state does `best(i)` have, and what's the total cost?"
    n + 2 states, O(1) work each (two lookups and a max): O(n).

<div class="done-box" data-lesson="27.1"></div>
