# 26.1 Greedy choices and exchange arguments

*Core · about 40 minutes · builds on [13.2](../core/intervals.md), [3.3](../foundations/invariants-and-induction.md)*

**You already know** how to sort intervals and sweep over them.

**After this lesson you'll be able to** recognise when taking the locally best option at every step gives the best
overall answer, prove it with an **exchange argument**, and spot when a greedy rule is wrong.

## The problem

Given meetings as intervals, choose as many as possible so that none overlap. Many rules sound reasonable: shortest
first? earliest start first? fewest conflicts first? Only one of them is always right, and guessing is how greedy
solutions fail in interviews.

## The idea: commit to one choice, never undo it

A **greedy algorithm** builds the answer one decision at a time, each time taking what looks best right now, and never
reconsiders. It's fast and simple, but only correct when the problem has the **greedy choice property**: some optimal
answer starts with the greedy choice.

For the meetings: **pick the meeting that ends earliest**, then repeat on the meetings that start after it ends.

```python
--8<-- "dsa/u26_greedy_dp.py:activity"
```

## Proving it: the exchange argument

Take any optimal selection, sorted by end time. Compare its first meeting with the greedy first meeting g, which ends
earliest of all. Replace the optimal first meeting with g: g ends no later, so it still doesn't overlap the second
meeting. The new selection is the same size, so it's also optimal, and it starts with g. Repeat the argument on the
rest. So greedy loses nothing at any step.

**This is the pattern of every greedy proof: show you can exchange part of any optimal answer for the greedy choice
without making it worse.**

Counterexamples kill the other rules:

| Rule | Fails on | Why |
| --- | --- | --- |
| Earliest start | [0, 10], [1, 2], [3, 4] | Picks [0, 10], which blocks two meetings |
| Shortest first | [0, 5], [4, 7], [6, 10] | Picks [4, 7], which blocks both others |

Before trusting a greedy rule, spend two minutes hunting for a counterexample on tiny inputs.

## Two more classics

**Jump game:** `jumps[i]` is the longest jump from i. Track the furthest index reachable so far; if the scan reaches an
index beyond it, the end is unreachable. For the fewest jumps, treat each jump as a BFS level (lesson 21.2): within the
current range, find the furthest next range.

```python
--8<-- "dsa/u26_greedy_dp.py:jump"
```

**Gas station:** if the total gas is at least the total cost, a valid start exists. Scan with a running tank; whenever
it goes negative at station i, no start between the current start and i can work (each would arrive at i with even
less fuel), so restart at i + 1.

```python
--8<-- "dsa/u26_greedy_dp.py:gas"
```

All three are checked against brute force (all subsets of intervals, BFS over positions, simulating every start).

## Greedy or dynamic programming?

If an exchange argument works, greedy is simpler and faster. If every greedy rule you try has a counterexample, the
choices interact, and you need to compare several options per step: that's dynamic programming (lesson 27.1). Coin
change is the standard warning: with coins {1, 3, 4} and amount 6, "largest coin first" gives 4 + 1 + 1 (three coins)
but 3 + 3 uses two.

## Practice

--8<-- "practice-26.1.md"

## Quick check

??? question "Why does sorting by end time, not start time, work for choosing meetings?"
    Ending earliest leaves the most room for everything after it, and the exchange argument shows that choice is
    never worse than any optimal answer's first meeting.

<div class="done-box" data-lesson="26.1"></div>
