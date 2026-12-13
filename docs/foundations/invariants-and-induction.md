# 3.3 Loop invariants and induction

*Core · about 30 minutes · builds on [2.1](counting-steps.md), [0.2](../start/solving-unseen-problems.md)*

Testing a loop on a few examples tells you it works on those examples. It doesn't tell you it works on the input the interviewer is about to
try. This lesson gives you the tool for that: the *loop invariant*, a sentence that's true every time the loop comes round, and that, at the end,
says the answer is correct. It's the main defence against off-by-one bugs, and it's the best answer to the interview question "why does this work?".
Its twin, *induction*, does the same job for recursion.

## Where it starts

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

Here is the invariant, stated after the first i days have been processed: `lowest_so_far` is the smallest of those i prices (infinity
if i = 0), and `best` is the largest profit of any trade whose sell day is among those i days (0 if none is profitable).

An invariant argument always has three parts. At the *start*, with no days processed, `lowest_so_far` is infinity and `best` is 0, so the
invariant holds. To *keep* it, take day i with price p. A trade selling on day i does best by buying on the cheapest earlier day, which by the
invariant is `lowest_so_far`, so the new `best` is the better of the old best and p − `lowest_so_far`. Then including p in the minimum makes
`lowest_so_far` correct for i + 1 days. The invariant holds again. At the *finish*, after all n days, the invariant says `best` is the best
profit over every possible sell day, which is exactly the answer.

Notice how the invariant also explains the *order* of the two lines: the profit must use the minimum of the days
*before* today, so it's computed before today's price joins the minimum.

## Induction: the same argument for statements about n

*Mathematical induction* proves a statement for every n = 1, 2, 3, … in two steps. First, the *base*: prove it for the smallest n.
Then the *step*: assuming it holds for some n, prove it for n + 1. Like a row of dominoes, the first falls, and each one knocks over the next.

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

## Mistakes people make

- An invariant that doesn't mention the processed part ("best is a number") is true but proves nothing.
- Checking only the start. The *keep* step is where off-by-one bugs show up.
- Forgetting the finish. The invariant must actually imply the answer when the loop stops.

## Check yourself

??? question "State an invariant for: `total = 0; for i in range(len(a)): total += a[i]`."
    Before the iteration with index i, `total` equals a[0] + … + a[i − 1] (0 when i = 0). When the loop ends, i has
    reached len(a), so `total` is the sum of the whole list.

??? question "Use induction to show 1 + 2 + 4 + … + 2ᵏ = 2^(k+1) − 1."
    Base k = 0: 1 = 2 − 1. Step: if it holds for k, adding 2^(k+1) gives 2^(k+1) − 1 + 2^(k+1) = 2^(k+2) − 1, the
    formula for k + 1.

<div class="done-box" data-lesson="3.3"></div>
