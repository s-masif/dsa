# 26.1 Greedy choices and exchange arguments

*Core · about 80 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [13.1](../core/sorting-as-a-tool.md), [13.2](../core/intervals.md)*

A *greedy* algorithm builds its answer one decision at a time, always taking whatever looks best right now, and never going back to
reconsider. Pay a sum with the largest coin that fits, then the largest that fits the rest. Pick the meeting that ends soonest, then the
next one that ends soonest. Greedy algorithms are usually short and fast, and when they're right, they're the best solution there is.

The catch is in "when they're right". Many greedy rules sound perfectly sensible and are simply wrong, and a wrong greedy rule passes the
easy tests and fails the tricky ones. So this lesson is as much about *checking* greedy ideas as about using them. You'll learn the
standard way to prove a greedy rule correct, the *exchange argument*, the habit of hunting for counterexamples on tiny inputs, and how to
tell when a problem needs the more careful dynamic programming of the following lessons instead.

## A problem where only one rule works

Given meetings as intervals, choose as many as possible so that none overlap. Several rules sound reasonable. Take the shortest meeting
first, because it blocks the least time. Take the one that starts earliest. Take the one that clashes with the fewest others. Only one
rule is always right: **take the meeting that ends earliest**, then repeat with the meetings that start after it ends.

```python
--8<-- "dsa/u26_greedy_dp.py:activity"
```

The intuition is that ending early leaves the most room for everything else. But intuition is how wrong greedy rules get accepted, so
let's prove it.

## Proving it: the exchange argument

Take any optimal selection of meetings, sorted by end time, and compare its first meeting with the greedy first meeting g, the one that
ends earliest of all. Swap the optimal selection's first meeting for g. Since g ends no later, it still doesn't overlap the second meeting
of the selection. The new selection has the same number of meetings, so it's also optimal, and it now starts with the greedy choice. Now
apply the same argument to the remaining meetings, the ones that start after g ends. Step by step, any optimal answer can be turned into the
greedy answer without getting worse, so the greedy answer is optimal.

That's the pattern of nearly every greedy proof: **show that you can exchange part of any optimal answer for the greedy choice without making
it worse**. If you can't find such an exchange, be suspicious of the rule.

The other rules fail on tiny examples. "Earliest start" fails on `[0, 10], [1, 2], [3, 4]`: it picks `[0, 10]`, which blocks two meetings.
"Shortest first" fails on `[0, 5], [4, 7], [6, 10]`: it picks `[4, 7]`, which clashes with both others. Before trusting any greedy rule, spend
two minutes trying to break it on inputs of three or four items. It's the cheapest bug-finding there is.

## Two more classics

**Jump game.** `jumps[i]` is the longest jump you can make from position i. Can you reach the end? Walk left to right, keeping the furthest
position reachable so far; if you ever stand on a position beyond it, you're stuck. For the *fewest* jumps, think of each jump as a level of
BFS (lesson 21.2): all positions reachable with one jump form level 1, and the furthest position reachable from anywhere in level k bounds level
k + 1.

```python
--8<-- "dsa/u26_greedy_dp.py:jump"
```

**Gas station.** Stations on a circular road each give some gas, and driving to the next one costs some. From which station can you complete
the circle? If the total gas is at least the total cost, a valid start exists. Drive from station 0 with a running tank; whenever the tank goes
negative at station i, no start from the current start up to i can work, because each of them would arrive at i with even less fuel. So restart
at i + 1.

```python
--8<-- "dsa/u26_greedy_dp.py:gas"
```

All three functions are checked against brute force: every subset of intervals, BFS over positions, and simulating every possible start.

## The kinds of greedy problems

**Sort, then take.** Many greedy solutions start by sorting, and the sort order *is* the greedy rule. Sort by end time and take what fits
(meetings, arrows). Sort both sides and match smallest with smallest (cookies and children, boats and people).

**Reach as far as possible.** Keep the furthest point reachable, or the furthest end of the current part, and extend it as you go (jump game,
partition labels).

**Restart when it can't work.** Running totals that go negative prove that a whole stretch of starting points is useless, so the search jumps past
all of them at once (gas station, and Kadane's algorithm from lesson 9.1 is the same idea).

**Track a range of possibilities.** When a choice can be put off, keep the range of states it could lead to, such as the fewest and most open brackets,
and check that the range stays valid (Valid Parenthesis String below).

**Smallest first must start something.** In "split into groups" problems, the smallest remaining item has no smaller partner, so it must start a group,
which forces the whole group (Hand of Straights below).

## Greedy or dynamic programming?

If an exchange argument works, greedy is simpler and faster. If every greedy rule you try has a counterexample, the choices interact, and you need to
compare several options at each step, which is dynamic programming (lesson 27.1). Coin change is the standard warning: with coins {1, 3, 4} and amount 6,
"largest coin first" gives 4 + 1 + 1, three coins, but 3 + 3 uses two. The greedy rule happens to work for everyday coin systems like 1, 2, 5, 10, 20, 50,
which is why it feels right, but not for every set of coins.

## Spotting it in a problem

Greedy is worth trying when the problem asks for a **maximum or minimum count** (most meetings, fewest arrows, fewest jumps), when **sorting** the input
makes the next choice obvious, and when the constraints are large (10⁵ items), which rules out anything slower than O(n log n). Always look for a
counterexample, and if the problem smells like "every choice affects every later one", reach for dynamic programming.

## Worked problems

### LeetCode 55, 45, 134 and 435 · the classics above

Jump Game (55) and Jump Game II (45) are the reach-as-far-as-possible functions above; Gas Station (134) is the restart rule. Non-overlapping Intervals
(435) asks for the fewest intervals to *remove* so the rest don't overlap, which is the total minus the most you can *keep*, the earliest-end rule. Note that
in 435, intervals that only touch, like `[1,2]` and `[2,3]`, don't overlap. The tests compare all four with exhaustive search.

### LeetCode 455 · Assign Cookies (Easy)

Each child has a greed factor `g[i]`, and each cookie a size `s[j]`. A child is content with a cookie at least as large as their greed factor, and each child
gets at most one cookie. Maximise the number of content children.

Sort both lists. Then give out cookies from smallest to largest, and offer each one to the least greedy child still waiting. If it's big enough, that child is
content and we move to the next child; if not, the cookie is too small for every waiting child, so we throw it away. The exchange argument: in any optimal
assignment, the least greedy child can be given the smallest cookie that satisfies them without making anyone else worse off, because any cookie they were given
instead is at least as big and could be handed to whoever had the smaller one.

```python
--8<-- "dsa/worked/l26_1.py:lc455"
```

Sorting costs O(n log n + m log m), and the pass O(m). The tests compare it with trying every one-to-one assignment of cookies to children.

### LeetCode 452 · Minimum Number of Arrows to Burst Balloons (Medium)

Balloons are intervals on a line. An arrow shot at position x bursts every balloon with start ≤ x ≤ end. Find the fewest arrows that burst all the balloons.

This is the meetings problem turned around. Sort the balloons by where they *end*. The balloon that ends first must be hit by some arrow, and the best place to
put that arrow is as far right as possible, at its end, because that hits the most other balloons too. Then skip every balloon that arrow already bursts (those
that start at or before it), and repeat with the next balloon that isn't burst.

```python
--8<-- "dsa/worked/l26_1.py:lc452"
```

O(n log n) for the sort. Note that `start > last_shot` uses a strict comparison, because a balloon that starts exactly at the arrow's position is burst: here,
touching counts, unlike in Non-overlapping Intervals. The tests compare it with trying every set of arrow positions at balloon ends.

### LeetCode 763 · Partition Labels (Medium)

Split a string into as many parts as possible so that each letter appears in at most one part, and return the sizes of the parts. For
`"ababcbacadefegdehijhklij"` the answer is `[9,7,8]`.

First record where each letter appears for the last time. Then walk the string. The current part must stretch at least as far as the last copy of every letter
it contains, so keep `end` as the furthest last position seen so far. When the walk reaches `end`, every letter in the part has appeared for the last time, so we
can cut there, and cutting as early as possible leaves the most room for more parts.

```python
--8<-- "dsa/worked/l26_1.py:lc763"
```

Two passes, O(n) time, and O(26) memory for the last positions. The tests compare it with trying every way to cut the string and keeping the one with the most
parts.

### LeetCode 678 · Valid Parenthesis String (Medium)

A string has `(`, `)` and `*`, where each `*` can be a `(`, a `)` or nothing. Can the string be made into a balanced bracket string?

Trying all three options for every `*` is exponential. The greedy idea is to stop deciding. Keep a *range* for the number of open brackets: `low`, the fewest that
could be open, and `high`, the most. A `(` raises both, a `)` lowers both, and a `*` lowers `low` and raises `high`, since it could be either. If `high` ever goes
negative, even treating every `*` as `(` leaves too many `)`, so it's impossible. `low` is never allowed below 0, because a negative count of open brackets isn't a
state we'd choose. At the end, the string can be balanced if 0 is in the range, which means `low` is 0.

```python
--8<-- "dsa/worked/l26_1.py:lc678"
```

One pass, O(n) time and O(1) memory. There's also an O(n³) dynamic programming solution, and a two-pass greedy version that scans left to right and right to left. The
tests compare this function with trying every way to replace each `*`.

### LeetCode 846 · Hand of Straights (Medium)

Can the cards in `hand` be rearranged into groups of `groupSize` consecutive values, using every card? `[1,2,3,6,2,3,4,7,8]` with group size 3 can:
`[1,2,3]`, `[2,3,4]`, `[6,7,8]`.

The smallest card has no smaller card to follow, so it must *start* a group, and that group is then forced: the next `groupSize` values. If the smallest value appears
`need` times, then `need` groups start there, and each of the following values must appear at least `need` times. Use them up and repeat with the smallest value left.

```python
--8<-- "dsa/worked/l26_1.py:lc846"
```

Sorting the distinct values costs O(k log k), and each group step is O(groupSize), so the total is O(n log n). Handling all `need` copies of the smallest value at once,
instead of one group at a time, keeps it fast when values repeat a lot. The tests compare it with removing groups one by one, always starting from the smallest card.

### LeetCode 1899 · Merge Triplets to Form Target Triplet (Medium)

You have a list of triplets. An operation picks two of them and replaces one with their elementwise maximum. Can you make the target triplet appear?

Merging only ever takes maximums, so any triplet with a value *above* the target in some position is poison: using it would push that position past the target forever.
Throw those away. Every remaining triplet is safe to merge, because merging safe triplets never exceeds the target. So merge them all, in your head, and check whether each
of the three positions reaches its target value in at least one safe triplet.

```python
--8<-- "dsa/worked/l26_1.py:lc1899"
```

One pass, O(n). The tests compare it with trying every subset of triplets and taking their maximum, on small random inputs.

## Mistakes people make

Trusting a greedy rule without trying to break it is the big one. Sorting by the wrong key, such as start instead of end for meetings, is the usual form it takes. Mixing
up whether touching intervals overlap (they don't in Non-overlapping Intervals, they do for arrows) gives off-by-one answers. And using greedy for coin change with arbitrary
coins gives too many coins.

## Practice

--8<-- "practice-26.1.md"

## Check yourself

??? question "Why does sorting by end time, not start time, work for choosing meetings?"
    Ending earliest leaves the most room for everything after it, and the exchange argument shows that choice is never worse than any optimal answer's first meeting.

??? question "Give a coin set where 'largest coin first' fails."
    Coins {1, 3, 4} and amount 6: greedy takes 4 + 1 + 1 (three coins), but 3 + 3 uses two.

??? question "In Valid Parenthesis String, why is `low` reset to 0 when it goes negative?"
    `low` is the fewest open brackets we could have. A negative number isn't possible, so choosing the `*`s differently keeps at least 0 open; we never need to rely on a
    state below 0.

## Follow-ups interviewers ask

??? question "How do you convince yourself a greedy rule is right before coding it?"
    Try to break it on small inputs, ideally by comparing with a brute force, then sketch an exchange argument: take any optimal answer and show you can
    swap in the greedy choice without making it worse.

??? question "Jump Game II: why does counting how often you extend the reach give the fewest jumps?"
    It's BFS by levels in disguise. Everything reachable with j jumps forms a range; the next range ends at the furthest point reachable from it, so each
    extension is one more jump.

??? question "Gas Station: why can you skip every station between the old start and the failure point?"
    Each of them was reached with a non-negative tank from the old start, so starting at them with an empty tank can only be worse, and they'd fail at the
    same point or earlier.
<div class="done-box" data-lesson="26.1"></div>
