# 29.2 Two-player games and minimax

*Extended · about 60 minutes · builds on [27.1](memoization.md), [28.1](dp-2d.md)*

A whole family of interview problems describes a game: two players take turns removing stones, picking numbers from the ends of a
row, or adding to a running total, and the question is whether the first player can win, or how much they can collect, "assuming both
play optimally". The phrase *play optimally* is the clue. It means you can't simulate one particular game; you have to consider every
move each player might make, and assume each player picks the move that's best for them. That's a search over a tree of moves, and with
memoization (lesson 27.1) it becomes a DP.

This lesson gives you one way of thinking that covers all of these problems: describe the position, then ask what the player whose turn it
is can guarantee from there.

## The idea: winning and losing positions

Start with the simplest kind of game: someone wins and someone loses, and there's no score. Every position is either a *winning* position
for the player about to move or a *losing* one, and two rules decide which:

- A position is **winning** if *at least one* move leads to a position that is losing for the opponent.
- A position is **losing** if *every* move leads to a position that is winning for the opponent (including when there are no moves at all
  and that means you've lost).

That's all. You compute it from the end of the game backwards, which is exactly what a memoized recursion does.

Take the Nim game below: there are n stones, you can take 1, 2 or 3, and whoever takes the last stone wins. With 0 stones left, the player to
move has already lost (the opponent took the last one). With 1, 2 or 3 stones you take them all and win. With 4 stones, every move leaves 3,
2 or 1, all winning for the opponent, so 4 is losing. With 5, 6 or 7 you can leave the opponent 4, so those are winning. The pattern repeats
every 4, and the whole game reduces to `n % 4 != 0`. Often, working out the small cases by hand like this either solves the problem or shows
you what the DP needs to track.

## Games with scores: the margin trick

When the game has scores (collect as many stones as you can), "winning" isn't enough. The standard approach is to compute the best *margin*:
my total minus my opponent's total, from this position onwards, when both play well. The recurrence is neat because the game is symmetric.
After I make a move and gain some points, the opponent faces the remaining position and, by the same definition, gets *their* best margin
against me. So:

> my best margin here = max over my moves of (points I gain − opponent's best margin in the position I leave)

This is called *minimax* in its compact *negamax* form: one function for both players, with a minus sign doing the switching. For a row of
values where each player takes from either end, the position is the interval that's left, i to j:

```python
--8<-- "dsa/worked/l29_2.py:best-margin"
```

Here is the table filled by interval length for [1, 5, 233, 7], the example where taking the bigger end loses:

<div class="stepper" data-trace="margin-table"></div>

There are O(n²) intervals and each tries two moves, so it's **O(n²)** time and memory. The first player wins if the margin is positive, ties if
it's zero.

## The kinds of game problems

**Pattern games.** Tiny state (just a number), and the small cases show a formula. Nim Game below. Always try the first ten positions by hand
before writing a DP.

**Interval games.** Players take from the ends of a row; the state is the remaining interval. Stone Game and Predict the Winner below.

**Games with extra state.** The allowed moves depend on something besides the position, like "you may take up to 2M piles, and M grows".
Add that to the state. Stone Game II below.

**Games over sets of used items.** Each number can be used once, so the state is *which* numbers are gone: a bitmask, as in lesson 29.1.
Can I Win below.

## Spotting it in a problem

Look for **two players**, **turns**, and the phrase **"play optimally"** or "both players play their best". Then ask: what describes a
position completely? Stones left, the interval left, a bitmask of used numbers, plus whose turn it is (which the margin trick lets you drop).
If the number of positions is small enough to list, memoize over it.

## Worked problems

### LeetCode 292 · Nim Game (Easy)

There are n stones. Players alternately remove 1 to 3 stones, and whoever removes the last one wins. You go first. Can you win?

The hand analysis above gives the answer. Positions that are multiples of 4 are losing for the player to move, because whatever you take
(1 to 3), the opponent takes the rest of 4 and hands you the next multiple of 4, down to 0.

```python
--8<-- "dsa/worked/l29_2.py:lc292"
```

O(1). The tests check the formula against the winning/losing table built from the two rules, for n up to 200.

### LeetCode 486 · Predict the Winner (Medium)

Players take a number from either end of a list until it's empty. Player 1 moves first. Return true if player 1's total is at least player 2's
(a tie counts as a win for player 1).

This is exactly `best_margin`. Player 1's total minus player 2's total is the margin from the full list, and a tie counts, so compare with ≥ 0.

```python
--8<-- "dsa/worked/l29_2.py:lc486"
```

O(n²) with n ≤ 20. The tests compare it with a plain recursive search that tracks both players' totals separately and has no memo, a different
formulation that should agree.

### LeetCode 877 · Stone Game (Medium)

The same game, but with an even number of piles and an odd total, so there's never a tie. Can the first player (Alice) win?

The same margin, checked for > 0:

```python
--8<-- "dsa/worked/l29_2.py:lc877"
```

You may have heard that the answer is always true here. That's correct, and the reason is a nice argument. Colour the piles alternately, like a chessboard.
With an even number of piles, the first player can always take a pile of whichever colour she chooses, and force the opponent to take the
other colour on every turn. One colour has a larger total (the sum is odd, so they can't be equal), so she just takes all of that colour. In an
interview, give the DP first (it's what's being tested) and mention the shortcut as an observation. The tests check the DP against the
two-total search on random inputs with an odd total, and so the shortcut too: the DP said true on every one.

### LeetCode 1140 · Stone Game II (Medium)

Piles stand in a row. On your turn, with M starting at 1, you take all the stones from the first X remaining piles, for any X from 1 to 2M, and
then M becomes max(M, X). Return the most stones the first player can get.

Here the moves depend on M, so the state is (i, M): the first pile left and the current M. Because the total left is fixed, "the most I can get"
equals "all that's left minus the least my opponent can get after my move". Suffix sums make "all that's left" O(1).

```python
--8<-- "dsa/worked/l29_2.py:lc1140"
```

There are O(n²) states (i up to n, M up to n) and each tries up to 2M moves, so O(n³) in the worst case, which is fine for n ≤ 100. When the
player may take everything that's left, they should, which ends the recursion early. The tests compare it with a plain search over both
players' totals.

### LeetCode 464 · Can I Win (Medium)

Players take turns choosing a number from 1 to `maxChoosableInteger`, each number at most once, adding it to a running total. Whoever first makes
the total reach `desiredTotal` or more wins. Can the first player force a win?

The state is which numbers have been used, as a bitmask. The total isn't extra information, because it's the sum of the used numbers, so the memo
effectively has one entry per mask. From a position, you win if some unused number reaches the target immediately, or leaves the opponent in a
losing position.

```python
--8<-- "dsa/worked/l29_2.py:lc464"
```

There are at most 2²⁰ masks, each trying up to 20 numbers: about 2 × 10⁷ steps in the worst case. That's heavy in Python (around two seconds on our
test machine for the worst input) but it's the standard solution. The check at the start matters: if all numbers together can't reach the target,
nobody wins, and the answer is false. The tests compare it with a plain game-tree search over tuples of unused numbers, with no memo.

## Mistakes people make

**Simulating one greedy game.** "Take the bigger end" is not optimal play. Example: [1, 5, 233, 7]: taking 7 (the bigger end) lets the opponent take
233. You must consider every move.

**Tracking whose turn it is when you don't need to.** The margin trick makes the function the same for both players. If you do track the turn, the
two branches must use max for one player and min for the other, and it's easy to mix them up.

**Forgetting that the state must describe the whole position.** In Stone Game II, (i) alone isn't enough: M changes the allowed moves.

**Missing the impossible case** in Can I Win, where the sum of all numbers is below the target.

## Practice

--8<-- "practice-29.2.md"

## Check yourself

??? question "State the two rules for winning and losing positions."
    A position is winning if some move leads to a losing position for the opponent. It's losing if every move leads to a winning position for the opponent
    (or there are no moves and that means you've lost).

??? question "Why is it 'points gained minus the opponent's best margin', with a minus sign?"
    The opponent's best margin is their total minus mine from the remaining position. Subtracting it turns it back into mine minus theirs.

??? question "In Nim with moves of 1 to 5 stones, which positions are losing?"
    Multiples of 6. Whatever you take (1 to 5), the opponent can take the rest of 6.

## Follow-ups interviewers ask

??? question "Can you make Predict the Winner use O(n) memory?"
    Yes. Fill the interval table by length, or by i from right to left. Each row only needs the row below it, so keep one list and update it
    in place, as in lesson 27.2.

??? question "How would you also return the moves, not just the result?"
    Store the best move with each state, or recompute it from the memo: at each step take the move whose value equals the state's value.

??? question "What if there are three players?"
    The margin trick doesn't apply directly, because 'my score minus theirs' has no single opponent. You'd return a tuple of scores per state
    and let the player to move maximise their own entry.

<div class="done-box" data-lesson="29.2"></div>
