# 2.1 Counting steps

*Core · about 30 minutes · builds on [1.2](python-containers.md)*

Before you can say whether a solution is fast enough, you need a way to measure it that doesn't depend on your laptop, your
Python version or the weather. The measure this handbook uses is simple: count how many times the innermost line of the code runs, as a
formula in n, the size of the input. This lesson teaches that counting on the handful of loop shapes that make up nearly all algorithm
code. The next lesson turns the formulas into the O(...) notation you'll see everywhere.

## Where it starts

Two solutions to the same task both pass your three test cases. Which one should you submit? Timing them on your laptop
is unreliable: the answer changes with the machine and the input you happened to try. Instead we ask a question that
doesn't depend on the machine: **how does the number of basic steps grow as the input grows?**

A *basic step* is anything whose cost doesn't depend on *n*: an addition, a comparison, reading `a[i]`, a dict lookup
(on average). We count how many of these happen, as a function of *n*.

## Pattern 1: one loop

```python
--8<-- "dsa/u02_counting.py:single"
```

The body runs once for each `i` in `range(n)`: exactly **n** times.

## Pattern 2: a loop inside a loop

```python
--8<-- "dsa/u02_counting.py:nested"
```

For each of the *n* values of `i`, the inner loop runs *n* times, so the body runs **n × n = n²** times. Doubling *n*
makes the work four times larger.

## Pattern 3: the inner loop depends on the outer one

Very common: compare every item with every *later* item.

```python
--8<-- "dsa/u02_counting.py:triangle"
```

??? question "Try it first: count the steps for n = 4"
    `i = 0`: j runs over 1, 2, 3 (3 steps). `i = 1`: j over 2, 3 (2 steps). `i = 2`: j = 3 (1 step). `i = 3`: none.
    Total 3 + 2 + 1 + 0 = 6.

In general the total is (n − 1) + (n − 2) + … + 1 + 0. This sum equals **n(n − 1) / 2** (lesson 3.2 shows why).
For n = 1000 that's 499,500. It's about half of n², but it still grows like n²: doubling n roughly quadruples it.

## Pattern 4: halving

```python
--8<-- "dsa/u02_counting.py:halving"
```

Each step cuts `n` in half (rounding down) until it reaches 0. Starting from 1,000,000 that takes only **20** steps,
because 2²⁰ is just over a million. The number of halvings is about log₂ n (lesson 3.1 explains logarithms). This is
why binary search (lesson 12.1) is so fast.

## Pattern 5: loops one after another

```python
--8<-- "dsa/u02_counting.py:sequential"
```

Loops in sequence **add**: n + n². Loops inside each other **multiply**. When *n* is large the n² part dominates
completely: for n = 1000, it's 1,000,000 against 1,000.

## Pattern 6: a nested loop that's cheaper than it looks

```python
--8<-- "dsa/u02_counting.py:doubling-inner"
```

There are two loops, but the inner one runs 1, then 2, then 4, … times, and `size` only doubles about log₂ n times.
The total is 1 + 2 + 4 + … up to the largest power of two that's at most n, which is **less than 2n**. So this is
linear, not quadratic. **Two nested loops don't automatically mean n².** Always count what the inner loop actually
does. You'll meet this again when a pointer only ever moves forward (lesson 7.2).

## Summary of the counts

| Code shape | Steps | n = 1,000 |
| --- | --- | --- |
| One loop over n | n | 1,000 |
| Halving until 0 | about log₂ n | 10 |
| Two nested loops over n | n² | 1,000,000 |
| Every pair i < j | n(n − 1)/2 | 499,500 |
| Loop, then nested loop | n + n² | 1,001,000 |
| Doubling inner loop | less than 2n | 1,023 |

Our tests check every one of these counts exactly.

## Hidden loops

A single line can hide a loop. In each of these, the line itself costs about n steps (lesson 1.2):

```python
if x in some_list:   # scans the list
total = sum(values)  # visits every value
copy = items[:]      # copies every item
items.pop(0)         # shifts every item
```

So this innocent-looking function does about n² steps, not n:

```python
def has_duplicate(items):
    for i, x in enumerate(items):
        if x in items[i + 1:]:   # slice copy + scan: about n - i steps
            return True
    return False
```

## Check yourself

??? question "How many times does the body run? `for i in range(n): for j in range(i): ...`"
    0 + 1 + 2 + … + (n − 1) = n(n − 1)/2. Same as pattern 3, counted from the other side.

??? question "A loop runs `while n > 1: n = n // 3`. Roughly how many steps for n = 1,000,000?"
    About log₃ 1,000,000, which is between 12 and 13 (3¹² = 531,441 and 3¹³ = 1,594,323). The loop runs 12 times.
    Dividing by any constant larger than 1 gives a logarithmic count.

```pycon
>>> n, steps = 1_000_000, 0
>>> while n > 1:
...     n //= 3
...     steps += 1
...
>>> steps
12
```

<div class="done-box" data-lesson="2.1"></div>
