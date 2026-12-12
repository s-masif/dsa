# 3.3 Loop invariants and induction

*Core · about 30 minutes · builds on [2.1](counting-steps.md), [0.2](../start/solving-unseen-problems.md)*

If you test a loop on a few examples, you know that it works on those examples. You do not know that it works on the input that the
interviewer will try next.

This lesson gives you the tool for that: the *loop invariant*. A loop invariant is a sentence that is true every time the loop starts a new pass.
At the end of the loop, that sentence says that the answer is correct.

The loop invariant is your main protection against *off-by-one* bugs (an index or a count that is one too large or one too small). It is also the
best answer to the interview question "why does this work?". Its twin, *induction*, does the same job for recursion.

## Where it starts

Tests show that a loop works on the inputs that you thought of. They cannot show that it works on inputs that you did not think of. Binary search
(lesson 12.1) is famous for this: it looks correct, but it fails on rare inputs. So we need a way to *argue* that code is correct.

## The idea: a sentence that stays true

A **loop invariant** is a statement about the variables. It is true **every time the loop is about to check its condition**. To use it, you show three
things:

1. **Start:** the statement is true before the first pass.
2. **Keep:** if the statement is true before a pass, the body of the loop keeps it true after the pass.
3. **Finish:** when the loop stops, the statement (plus the reason why the loop stopped) gives the answer that you want.

It is like climbing a ladder. You can reach the first step, and from any step you can reach the next one. So you can reach every step.

## Example: the running minimum

This is the loop from lesson 0.2:

```python
best = 0
lowest_so_far = float("inf")
for price in prices:
    best = max(best, price - lowest_so_far)
    lowest_so_far = min(lowest_so_far, price)
```

**The invariant.** After the loop has processed the first i days:

- `lowest_so_far` is the smallest of those i prices (infinity if i = 0);
- `best` is the largest profit of any trade whose sell day is one of those i days (0 if no trade is profitable).

**Start.** No days are processed yet. `lowest_so_far` is infinity, and `best` is 0. So the invariant is true.

**Keep.** Take day i, with price p.

1. A trade that sells on day i gets the best profit when it buys on the cheapest earlier day. By the invariant, that cheapest price is `lowest_so_far`.
2. So the new `best` is the larger of the old `best` and p − `lowest_so_far`. That is what the first line in the loop calculates.
3. The second line adds p to the minimum. Now `lowest_so_far` is correct for i + 1 days.

So the invariant is true again.

**Finish.** After all n days, the invariant says that `best` is the best profit over every possible sell day. That is exactly the answer.

The invariant also explains the *order* of the two lines. The profit must use the minimum of the days *before* today. So the profit line must come before
today's price joins the minimum.

## Induction: the same argument for statements about n

*Mathematical induction* proves a statement for every n = 1, 2, 3, … in two steps:

1. **The base:** prove the statement for the smallest n.
2. **The step:** assume that the statement is true for some n. Then prove it for n + 1.

Think of a row of dominoes. The first one falls, and each one knocks over the next. So all of them fall.

Example: 1 + 2 + … + n = n(n + 1)/2.

- Base, n = 1: 1 = 1 · 2 / 2. True.
- Step: suppose 1 + … + n = n(n + 1)/2. Add n + 1 to both sides. The right side becomes n(n + 1)/2 + (n + 1) = (n + 1)(n + 2)/2. That is the formula for
  n + 1. True.

A loop invariant is induction over the number of passes. You will use the same idea to prove that recursive functions are correct (lesson 14.1): assume
that the recursive calls work on smaller inputs, and show that the current call works.

## How to find an invariant

Ask: **"What do my variables mean, after the loop has looked at part of the input?"** Write the answer as a sentence that mentions the part that is
already processed. Good invariants usually sound like these:

- "`total` is the sum of `nums[0:i]`."
- "Everything left of `left` is smaller than the target; everything right of `right` is larger." (binary search)
- "`seen` contains every value in `nums[0:i]`." (hashing, lesson 5.1)
- "The window `nums[left:right]` contains no repeated character." (sliding window, lesson 7.2)

## Mistakes people make

- **An invariant that does not mention the processed part**, for example "best is a number". It is true, but it proves nothing.
- **Checking only the start.** The *keep* step is where off-by-one bugs appear.
- **Forgetting the finish.** When the loop stops, the invariant must really give the answer.

## Check yourself

??? question "State an invariant for: `total = 0; for i in range(len(a)): total += a[i]`."
    Before the pass with index i, `total` equals a[0] + … + a[i − 1] (0 when i = 0). When the loop ends, i has reached len(a), so `total` is the sum of the
    whole list.

??? question "Use induction to show 1 + 2 + 4 + … + 2ᵏ = 2^(k+1) − 1."
    Base, k = 0: 1 = 2 − 1. Step: if it is true for k, adding 2^(k+1) gives 2^(k+1) − 1 + 2^(k+1) = 2^(k+2) − 1. That is the formula for k + 1.

<div class="done-box" data-lesson="3.3"></div>
