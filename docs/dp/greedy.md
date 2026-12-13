# 26.1 Greedy choices and exchange arguments

*Core · about 80 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [13.1](../core/sorting-as-a-tool.md), [13.2](../core/intervals.md)*

A *greedy* algorithm builds its answer one decision at a time. It always takes whatever looks best now, and it never goes back to change a decision. Two examples:

- Pay a sum with the largest coin that fits, then the largest that fits the rest.
- Choose the meeting that ends soonest, then the next one that ends soonest.

Greedy algorithms are usually short and fast. When they are correct, they are the best solution there is.

**The problem is in "when they are correct".** Many greedy rules sound perfectly sensible and are simply wrong. A wrong greedy rule passes the easy tests and fails the
difficult ones. So this lesson is as much about *checking* greedy ideas as about using them. You will learn:

- the standard way to prove a greedy rule correct: the *exchange argument*;
- the habit of looking for counterexamples on tiny inputs;
- how to tell when a problem needs the more careful dynamic programming of the following lessons instead.

## A problem where only one rule works

Given meetings as intervals, choose as many as possible so that none overlap. Several rules sound reasonable:

- Take the shortest meeting first, because it blocks the least time.
- Take the one that starts earliest.
- Take the one that clashes with the fewest others.

Only one rule is always correct: **take the meeting that ends earliest.** Then repeat with the meetings that start after it ends.

```python
--8<-- "dsa/u26_greedy_dp.py:activity"
```

The intuition is that ending early leaves the most room for everything else. But intuition is how wrong greedy rules get accepted. So here is the proof.

## Proving it: the exchange argument

1. Take any optimal selection of meetings, sorted by end time.
2. Compare its first meeting with the greedy first meeting g: the one that ends earliest of all.
3. Swap the optimal selection's first meeting for g. g ends no later, so it still does not overlap the second meeting of the selection.
4. The new selection has the same number of meetings. So it is also optimal, and it now starts with the greedy choice.
5. Now apply the same argument to the remaining meetings: the ones that start after g ends.

Step by step, any optimal answer can be changed into the greedy answer without getting worse. So the greedy answer is optimal.

That is the pattern of nearly every greedy proof:

> **Show that you can exchange part of any optimal answer for the greedy choice without making it worse.**

If you cannot find such an exchange, be suspicious of the rule.

**The other rules fail on tiny examples:**

- **"Earliest start"** fails on `[0, 10], [1, 2], [3, 4]`. It picks `[0, 10]`, which blocks two meetings.
- **"Shortest first"** fails on `[0, 5], [4, 7], [6, 10]`. It picks `[4, 7]`, which clashes with both others.

Before you trust any greedy rule, spend two minutes trying to break it on inputs of three or four items. It is the cheapest way to find bugs.

## Two more classics

**Jump game.** `jumps[i]` is the longest jump that you can make from position i. Can you reach the end?

- Walk left to right, keeping the furthest position reachable so far. If you ever stand on a position beyond it, you are stuck.
- For the *fewest* jumps, think of each jump as a level of BFS (lesson 21.2). All positions reachable with one jump form level 1. The furthest position reachable from anywhere in level k
  is the limit of level k + 1.

```python
--8<-- "dsa/u26_greedy_dp.py:jump"
```

**Gas station.** Stations on a circular road each give some gas, and driving to the next one costs some. From which station can you complete the circle?

- If the total gas is at least the total cost, a valid start exists.
- Drive from station 0 with a running tank.
- Whenever the tank goes negative at station i, no start from the current start up to i can work, because each of them would arrive at i with even less fuel. So restart at i + 1.

```python
--8<-- "dsa/u26_greedy_dp.py:gas"
```

All three functions are checked against brute force: every subset of intervals, BFS over positions, and simulating every possible start.

## The kinds of greedy problems

**Sort, then take.** Many greedy solutions start by sorting, and the sort order *is* the greedy rule.

- Sort by end time, and take what fits (meetings, arrows).
- Sort both sides, and match smallest with smallest (cookies and children, boats and people).

**Reach as far as possible.** Keep the furthest point reachable, or the furthest end of the current part, and extend it as you go (jump game, partition labels).

**Restart when it cannot work.** Running totals that go negative prove that a whole stretch of starting points is useless. So the search jumps past all of them at once (gas station; Kadane's
algorithm from lesson 9.1 is the same idea).

**Track a range of possibilities.** When a choice can wait, keep the range of states that it could lead to, such as the fewest and most open brackets. Check that the range stays valid (Valid
Parenthesis String, below).

**Smallest first must start something.** In "split into groups" problems, the smallest remaining item has no smaller partner. So it must start a group, and that forces the whole group (Hand of
Straights, below).

## Greedy or dynamic programming?

- **If an exchange argument works,** greedy is simpler and faster.
- **If every greedy rule that you try has a counterexample,** the choices interact. You need to compare several options at each step. That is dynamic programming (lesson 27.1).

**Coin change is the standard warning.** With coins {1, 3, 4} and amount 6, "largest coin first" gives 4 + 1 + 1: three coins. But 3 + 3 uses two. The greedy rule happens to work for everyday
coin systems like 1, 2, 5, 10, 20, 50. That is why it feels correct. But it does not work for every set of coins.

## Spotting it in a problem

Greedy is worth trying when:

- the problem asks for a **maximum or minimum count** (most meetings, fewest arrows, fewest jumps);
- **sorting** the input makes the next choice obvious;
- the limits are large (10⁵ items), which rules out anything slower than O(n log n).

Always look for a counterexample. And if the problem seems like "every choice affects every later one", use dynamic programming.

## Worked problems

### LeetCode 55, 45, 134 and 435 · the classics above

| Problem | Method |
| --- | --- |
| Jump Game (55), Jump Game II (45) | the reach-as-far-as-possible functions above |
| Gas Station (134) | the restart rule |
| Non-overlapping Intervals (435) | the fewest intervals to *remove* so that the rest do not overlap. That is the total minus the most that you can *keep*: the earliest-end rule. |

Note that in 435, intervals that only touch, like `[1,2]` and `[2,3]`, do not overlap.

The tests compare all four with exhaustive search.

### LeetCode 455 · Assign Cookies (Easy)

Each child has a greed factor `g[i]`, and each cookie has a size `s[j]`. A child is content with a cookie at least as large as their greed factor. Each child gets at most one cookie. Make the
number of content children as large as possible.

1. Sort both lists.
2. Give out cookies from smallest to largest. Offer each one to the least greedy child who is still waiting.
3. If it is big enough, that child is content, and we move to the next child.
4. If not, the cookie is too small for every waiting child, so we throw it away.

**The exchange argument.** In any optimal assignment, the least greedy child can be given the smallest cookie that satisfies them, without making anyone else worse off. Any cookie that they were
given instead is at least as big, and could be given to whoever had the smaller one.

```python
--8<-- "dsa/worked/l26_1.py:lc455"
```

**Cost.** Sorting costs O(n log n + m log m), and the pass O(m).

The tests compare it with trying every one-to-one assignment of cookies to children.

### LeetCode 452 · Minimum Number of Arrows to Burst Balloons (Medium)

Balloons are intervals on a line. An arrow shot at position x bursts every balloon with start ≤ x ≤ end. Find the smallest number of arrows that burst all the balloons.

This is the meetings problem turned around:

1. Sort the balloons by where they *end*.
2. The balloon that ends first must be hit by some arrow. The best place for that arrow is as far right as possible, at its end, because that also hits the most other balloons.
3. Skip every balloon that this arrow already bursts (those that start at or before it).
4. Repeat with the next balloon that is not burst.

```python
--8<-- "dsa/worked/l26_1.py:lc452"
```

**Cost.** O(n log n) for the sort.

**Note the strict comparison `start > last_shot`.** A balloon that starts exactly at the arrow's position is burst. Here, touching counts, unlike in Non-overlapping Intervals.

The tests compare it with trying every set of arrow positions at balloon ends.

### LeetCode 763 · Partition Labels (Medium)

Split a string into as many parts as possible, so that each letter appears in at most one part. Return the sizes of the parts. For `"ababcbacadefegdehijhklij"`, the answer is `[9,7,8]`.

1. First, record where each letter appears for the last time.
2. Then walk the string. The current part must stretch at least as far as the last copy of every letter that it contains. So keep `end` as the furthest last position seen so far.
3. When the walk reaches `end`, every letter in the part has appeared for the last time. So we can cut there.

Cutting as early as possible leaves the most room for more parts.

```python
--8<-- "dsa/worked/l26_1.py:lc763"
```

**Cost.** Two passes: O(n) time, and O(26) memory for the last positions.

The tests compare it with trying every way to cut the string, and keeping the one with the most parts.

### LeetCode 678 · Valid Parenthesis String (Medium)

A string has `(`, `)` and `*`. Each `*` can be a `(`, a `)` or nothing. Can the string be made into a balanced bracket string?

Trying all three options for every `*` is exponential.

**The greedy idea is to stop deciding.** Keep a *range* for the number of open brackets:

- `low`: the fewest that could be open;
- `high`: the most that could be open.

The updates:

- a `(` raises both;
- a `)` lowers both;
- a `*` lowers `low` and raises `high`, because it could be either.

**The checks:**

- **If `high` ever goes negative,** even treating every `*` as `(` leaves too many `)`. So it is impossible.
- **`low` is never allowed below 0,** because a negative count of open brackets is not a state that we would choose.
- **At the end,** the string can be balanced if 0 is in the range. That means that `low` is 0.

```python
--8<-- "dsa/worked/l26_1.py:lc678"
```

**Cost.** One pass: O(n) time and O(1) memory.

There is also an O(n³) dynamic programming solution, and a two-pass greedy version that scans left to right and right to left.

The tests compare this function with trying every way to replace each `*`.

### LeetCode 846 · Hand of Straights (Medium)

Can the cards in `hand` be rearranged into groups of `groupSize` consecutive values, using every card? `[1,2,3,6,2,3,4,7,8]` with group size 3 can: `[1,2,3]`, `[2,3,4]`, `[6,7,8]`.

1. **The smallest card has no smaller card to follow.** So it must *start* a group. That group is then forced: the next `groupSize` values.
2. **If the smallest value appears `need` times,** then `need` groups start there. Each of the following values must appear at least `need` times.
3. **Use them up,** and repeat with the smallest value left.

```python
--8<-- "dsa/worked/l26_1.py:lc846"
```

**Cost.** Sorting the distinct values costs O(k log k), and each group step is O(groupSize). So the total is O(n log n).

**Handling all `need` copies of the smallest value at once,** instead of one group at a time, keeps it fast when values repeat a lot.

The tests compare it with removing groups one by one, always starting from the smallest card.

### LeetCode 1899 · Merge Triplets to Form Target Triplet (Medium)

You have a list of triplets. An operation chooses two of them, and replaces one with their elementwise maximum. Can you make the target triplet appear?

**Merging only ever takes maximums.** So any triplet with a value *above* the target in some position is poison: using it would push that position past the target forever.

1. Throw those away.
2. Every remaining triplet is safe to merge, because merging safe triplets never goes above the target.
3. So merge them all, in your head. Check whether each of the three positions reaches its target value in at least one safe triplet.

```python
--8<-- "dsa/worked/l26_1.py:lc1899"
```

**Cost.** One pass: O(n).

The tests compare it with trying every subset of triplets and taking their maximum, on small random inputs.

## Mistakes people make

1. **Trusting a greedy rule without trying to break it.** This is the big one.
2. **Sorting by the wrong key,** such as start instead of end for meetings. That is the usual form of the first mistake.
3. **Mixing up whether touching intervals overlap.** They do not in Non-overlapping Intervals; they do for arrows. The answers are off by one.
4. **Using greedy for coin change with any coins.** It gives too many coins.

## Practice

--8<-- "practice-26.1.md"

## Check yourself

??? question "Why does sorting by end time, not start time, work for choosing meetings?"
    Ending earliest leaves the most room for everything after it. The exchange argument shows that this choice is never worse than any optimal answer's first meeting.

??? question "Give a coin set where 'largest coin first' fails."
    Coins {1, 3, 4} and amount 6. Greedy takes 4 + 1 + 1 (three coins), but 3 + 3 uses two.

??? question "In Valid Parenthesis String, why is `low` reset to 0 when it goes negative?"
    `low` is the fewest open brackets that we could have. A negative number is not possible. So choosing the `*`s differently keeps at least 0 open; we never need to rely on a
    state below 0.

## Follow-ups interviewers ask

??? question "How do you convince yourself a greedy rule is right before coding it?"
    Try to break it on small inputs, ideally by comparing with a brute force. Then sketch an exchange argument: take any optimal answer, and show that you can swap in the
    greedy choice without making it worse.

??? question "Jump Game II: why does counting how often you extend the reach give the fewest jumps?"
    It is BFS by levels in disguise. Everything reachable with j jumps forms a range. The next range ends at the furthest point reachable from it. So each extension is one more
    jump.

??? question "Gas Station: why can you skip every station between the old start and the failure point?"
    Each of them was reached with a non-negative tank from the old start. So starting at them with an empty tank can only be worse, and they would fail at the same point or
    earlier.
<div class="done-box" data-lesson="26.1"></div>
