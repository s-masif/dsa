# 29.2 Two-player games and minimax

*Extended · about 60 minutes · builds on [27.1](memoization.md), [28.1](dp-2d.md)*

A whole family of interview problems describes a game. Two players take turns removing stones, picking numbers from the ends of a row, or adding to a running total. The
question is whether the first player can win, or how much they can collect, "assuming that both play optimally".

**The words *play optimally* are the clue.** They mean that you cannot simulate one particular game. You must consider every move that each player might make, and assume that
each player chooses the move that is best for them. That is a search over a tree of moves. With memoization (lesson 27.1), it becomes a DP.

This lesson gives you one way of thinking that covers all of these problems:

1. Describe the position.
2. Ask what the player whose turn it is can guarantee from there.

## The idea: winning and losing positions

Start with the simplest kind of game: someone wins, someone loses, and there is no score. Every position is either a *winning* position for the player about to move, or a *losing*
one. Two rules decide which:

- A position is **winning** if *at least one* move leads to a position that is losing for the opponent.
- A position is **losing** if *every* move leads to a position that is winning for the opponent (including when there are no moves at all, and that means that you have lost).

That is all. You calculate it from the end of the game backwards. That is exactly what a memoized recursion does.

**Take the Nim game below.** There are n stones. You can take 1, 2 or 3, and whoever takes the last stone wins.

| Stones left | Result for the player to move | Why |
| --- | --- | --- |
| 0 | losing | the opponent took the last one |
| 1, 2, 3 | winning | take them all |
| 4 | losing | every move leaves 3, 2 or 1, and all of those are winning for the opponent |
| 5, 6, 7 | winning | you can leave the opponent 4 |

The pattern repeats every 4. So the whole game reduces to `n % 4 != 0`.

Often, working out the small cases by hand like this either solves the problem, or shows you what the DP needs to track.

## Games with scores: the margin trick

When the game has scores (collect as many stones as you can), "winning" is not enough.

**The standard method is to calculate the best *margin*:** my total minus my opponent's total, from this position onwards, when both play well.

The recurrence is neat, because the game is symmetric. After I make a move and gain some points, the opponent faces the remaining position. By the same definition, they get *their*
best margin against me. So:

> my best margin here = max over my moves of (points I gain − opponent's best margin in the position I leave)

This is called *minimax*, in its compact *negamax* form: one function for both players, with a minus sign doing the switching.

For a row of values where each player takes from either end, the position is the interval that is left, i to j:

```python
--8<-- "dsa/worked/l29_2.py:best-margin"
```

Here is the table filled by interval length for [1, 5, 233, 7]. In this example, taking the bigger end loses:

<div class="stepper" data-trace="margin-table"></div>

**Cost.** There are O(n²) intervals, and each tries two moves. So it is **O(n²)** time and memory.

The first player wins if the margin is positive, and ties if it is zero.

## The kinds of game problems

| Kind | State | Example |
| --- | --- | --- |
| **Pattern games** | tiny (just a number); the small cases show a formula. Always try the first ten positions by hand before you write a DP. | Nim Game, below |
| **Interval games** | players take from the ends of a row; the state is the remaining interval | Stone Game and Predict the Winner, below |
| **Games with extra state** | the allowed moves depend on something besides the position, like "you may take up to 2M piles, and M grows". Add that to the state. | Stone Game II, below |
| **Games over sets of used items** | each number can be used once, so the state is *which* numbers are gone: a bitmask, as in lesson 29.1 | Can I Win, below |

## Spotting it in a problem

**Look for:** **two players**, **turns**, and the words **"play optimally"** or "both players play their best".

**Then ask:** what describes a position completely? Stones left, the interval left, a bitmask of used numbers, plus whose turn it is (which the margin trick lets you drop). If the number of
positions is small enough to list, memoize over it.

## Worked problems

### LeetCode 292 · Nim Game (Easy)

There are n stones. Players take turns to remove 1 to 3 stones. Whoever removes the last one wins. You go first. Can you win?

The hand analysis above gives the answer. Positions that are multiples of 4 are losing for the player to move. Whatever you take (1 to 3), the opponent takes the rest of 4, and gives you
the next multiple of 4, down to 0.

```python
--8<-- "dsa/worked/l29_2.py:lc292"
```

**Cost.** O(1).

The tests check the formula against the winning/losing table built from the two rules, for n up to 200.

### LeetCode 486 · Predict the Winner (Medium)

Players take a number from either end of a list until it is empty. Player 1 moves first. Return true if player 1's total is at least player 2's. (A tie counts as a win for player 1.)

This is exactly `best_margin`. Player 1's total minus player 2's total is the margin from the full list. A tie counts, so compare with ≥ 0.

```python
--8<-- "dsa/worked/l29_2.py:lc486"
```

**Cost.** O(n²), with n ≤ 20.

The tests compare it with a plain recursive search that tracks both players' totals separately, and has no memo. That is a different formulation that should agree.

### LeetCode 877 · Stone Game (Medium)

The same game, but with an even number of piles and an odd total, so there is never a tie. Can the first player (Alice) win?

The same margin, checked for > 0:

```python
--8<-- "dsa/worked/l29_2.py:lc877"
```

**You may have heard that the answer is always true here.** That is correct, and the reason is a nice argument:

1. Colour the piles alternately, like a chessboard.
2. With an even number of piles, the first player can always take a pile of whichever colour she chooses. She can force the opponent to take the other colour on every turn.
3. One colour has a larger total. (The sum is odd, so the two totals cannot be equal.)
4. So she just takes all of that colour.

In an interview, give the DP first (it is what is being tested), and mention the shortcut as an observation.

The tests check the DP against the two-total search, on random inputs with an odd total. So they check the shortcut too: the DP said true on every one.

### LeetCode 1140 · Stone Game II (Medium)

Piles stand in a row. M starts at 1. On your turn, you take all the stones from the first X remaining piles, for any X from 1 to 2M. Then M becomes max(M, X). Return the most stones that the
first player can get.

**The moves depend on M,** so the state is (i, M): the first pile left, and the current M.

**The total left is fixed.** So "the most I can get" equals "all that is left, minus the least that my opponent can get after my move". Suffix sums make "all that is left" O(1).

```python
--8<-- "dsa/worked/l29_2.py:lc1140"
```

**Cost.** There are O(n²) states (i up to n, M up to n), and each tries up to 2M moves. So O(n³) in the worst case. That is fine for n ≤ 100.

**When the player may take everything that is left, they should.** That ends the recursion early.

The tests compare it with a plain search over both players' totals.

### LeetCode 464 · Can I Win (Medium)

Players take turns choosing a number from 1 to `maxChoosableInteger`, each number at most once, and add it to a running total. Whoever first makes the total reach `desiredTotal` or more wins.
Can the first player force a win?

**The state is which numbers have been used,** as a bitmask. The total is not extra information, because it is the sum of the used numbers. So the memo has, in effect, one entry for each mask.

**From a position, you win if some unused number:**

- reaches the target immediately; or
- leaves the opponent in a losing position.

```python
--8<-- "dsa/worked/l29_2.py:lc464"
```

**Cost.** There are at most 2²⁰ masks, each trying up to 20 numbers: about 2 × 10⁷ steps in the worst case. That is heavy in Python (around two seconds on our test machine for the worst input),
but it is the standard solution.

**The check at the start is important.** If all the numbers together cannot reach the target, nobody wins, and the answer is false.

The tests compare it with a plain game-tree search over tuples of unused numbers, with no memo.

## Mistakes people make

1. **Simulating one greedy game.** "Take the bigger end" is not optimal play. Example: in [1, 5, 233, 7], taking 7 (the bigger end) lets the opponent take 233. You must consider every move.
2. **Tracking whose turn it is when you do not need to.** The margin trick makes the function the same for both players. If you do track the turn, the two branches must use max for one player and
   min for the other. It is easy to mix them up.
3. **Forgetting that the state must describe the whole position.** In Stone Game II, (i) alone is not enough: M changes the allowed moves.
4. **Missing the impossible case** in Can I Win, where the sum of all numbers is below the target.

## Practice

--8<-- "practice-29.2.md"

## Check yourself

??? question "State the two rules for winning and losing positions."
    A position is winning if some move leads to a losing position for the opponent. It is losing if every move leads to a winning position for the opponent (or there are no
    moves, and that means that you have lost).

??? question "Why is it 'points gained minus the opponent's best margin', with a minus sign?"
    The opponent's best margin is their total minus mine, from the remaining position. Subtracting it changes it back into mine minus theirs.

??? question "In Nim with moves of 1 to 5 stones, which positions are losing?"
    Multiples of 6. Whatever you take (1 to 5), the opponent can take the rest of 6.

## Follow-ups interviewers ask

??? question "Can you make Predict the Winner use O(n) memory?"
    Yes. Fill the interval table by length, or by i from right to left. Each row only needs the row below it. So keep one list, and update it in place, as in lesson 27.2.

??? question "How would you also return the moves, not just the result?"
    Store the best move with each state, or calculate it again from the memo: at each step, take the move whose value equals the state's value.

??? question "What if there are three players?"
    The margin trick does not apply directly, because 'my score minus theirs' has no single opponent. You would return a tuple of scores for each state, and let the player
    to move make their own entry as large as possible.

<div class="done-box" data-lesson="29.2"></div>
