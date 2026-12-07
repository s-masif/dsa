# 3.3 Loop invariants and induction

*Core · about 30 minutes · builds on [2.1](counting-steps.md), [0.2](../start/solving-unseen-problems.md)*

**You already know** the running-minimum solution to the stock problem, and you have tested it on examples.

**After this lesson you'll be able to** explain *why* a loop is correct for every input, not just the ones you tried,
by stating a loop invariant. This is the main tool for avoiding off-by-one bugs and for answering "why does this
work?" in an interview.

## The problem

Tests show a loop works on the inputs you thought of. They can't show it works on inputs you didn't think of. Binary
search (lesson 12.1) is famous for looking right and failing on rare inputs. We need a way to *argue* correctness.

## The idea: a sentence that stays true

A **loop invariant** is a statement about the variables that's true **every time the loop is about to check its
condition**. You show three things:

1. **Start:** it's true before the first iteration.
2. **Keep:** if it's true before an iteration, the body keeps it true afterwards.
3. **Finish:** when the loop stops, the invariant (plus the reason the loop stopped) gives the answer you want.

It's like climbing a ladder: you can reach the first rung, and from any rung you can reach the next, so you can reach
every rung.

## Example: the running minimum

```python
best = 0
lowest_so_far = float("inf")
for price in prices:
    best = max(best, price - lowest_so_far)
    lowest_so_far = min(lowest_so_far, price)
```

**Invariant**, after processing the first *i* days:

- `lowest_so_far` is the smallest of those *i* prices (infinity if *i* = 0), and
- `best` is the largest profit of any trade whose sell day is among those *i* days (0 if none is profitable).

1. **Start (i = 0):** no days processed; `lowest_so_far` is infinity and `best` is 0. True.
2. **Keep:** take day *i* with price *p*. A trade selling on day *i* is best when it buys at the cheapest earlier
   day, which by the invariant is `lowest_so_far`. So the new `best` is the better of the old best and
   *p* − `lowest_so_far`. Then including *p* in the minimum makes `lowest_so_far` correct for *i* + 1 days. True again.
3. **Finish:** after all *n* days, `best` is the best profit over every possible sell day, which is the answer.

Notice how the invariant also explains the **order** of the two lines: the profit must use the minimum of the days
*before* today, so it's computed before today's price joins the minimum.

## Induction: the same argument for statements about n

**Mathematical induction** proves a statement for every n = 1, 2, 3, …:

1. **Base:** prove it for the smallest n.
2. **Step:** assuming it holds for n, prove it for n + 1.

Example: 1 + 2 + … + n = n(n + 1)/2.

- Base, n = 1: 1 = 1 · 2 / 2. True.
- Step: if 1 + … + n = n(n + 1)/2, then adding n + 1 gives n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2, which is the
  formula for n + 1. True.

A loop invariant is induction over the number of iterations. You'll use the same idea to prove recursive functions
correct (lesson 14.1): assume the recursive calls work on smaller inputs, and show the current call works.

## How to find an invariant

Ask: **"What do my variables mean, after the loop has looked at part of the input?"** Write the answer as a sentence
that mentions the part already processed. Good invariants usually sound like:

- "`total` is the sum of `nums[0:i]`."
- "Everything left of `left` is smaller than the target; everything right of `right` is larger." (binary search)
- "`seen` contains every value in `nums[0:i]`." (hashing, lesson 5.1)
- "The window `nums[left:right]` contains no repeated character." (sliding window, lesson 7.2)

## Common mistakes

- **An invariant that doesn't mention the processed part** ("best is a number") is true but proves nothing.
- **Checking only the start.** The *keep* step is where off-by-one bugs show up.
- **Forgetting the finish.** The invariant must actually imply the answer when the loop stops.

## Quick check

??? question "State an invariant for: `total = 0; for i in range(len(a)): total += a[i]`."
    Before the iteration with index i, `total` equals a[0] + … + a[i − 1] (0 when i = 0). When the loop ends, i has
    reached len(a), so `total` is the sum of the whole list.

??? question "Use induction to show 1 + 2 + 4 + … + 2ᵏ = 2^(k+1) − 1."
    Base k = 0: 1 = 2 − 1. Step: if it holds for k, adding 2^(k+1) gives 2^(k+1) − 1 + 2^(k+1) = 2^(k+2) − 1, the
    formula for k + 1.

<div class="done-box" data-lesson="3.3"></div>
