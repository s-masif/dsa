# 2.1 Counting steps

*Core · about 30 minutes · builds on [1.2](python-containers.md)*

Before you can say whether a solution is fast enough, you need a way to measure it. The measure must not depend on your laptop, on your Python
version, or on chance.

This handbook uses a simple measure: count how many times the innermost line of the code runs. Write the count as a formula in n, where n is the
size of the input.

This lesson teaches that counting on a small number of loop shapes. These shapes make up almost all algorithm code. The next lesson changes the
formulas into the O(...) notation that you will see everywhere.

## Where it starts

Two solutions to the same task both pass your three test cases. Which one should you submit?

You could time them on your laptop. But that is not reliable: the answer changes with the machine, and with the input that you happened to try.
So we ask a question that does not depend on the machine: **how does the number of basic steps grow when the input grows?**

A *basic step* is any operation whose cost does not depend on *n*. Examples: an addition, a comparison, reading `a[i]`, a dict lookup (on average).
We count how many basic steps happen, as a function of *n*.

## Pattern 1: one loop

```python
--8<-- "dsa/u02_counting.py:single"
```

The body runs once for each `i` in `range(n)`. So it runs exactly **n** times.

## Pattern 2: a loop inside a loop

```python
--8<-- "dsa/u02_counting.py:nested"
```

The outer loop takes *n* values of `i`. For each one, the inner loop runs *n* times. So the body runs **n × n = n²** times.

What this means in practice: if you double *n*, the work becomes four times larger.

## Pattern 3: the inner loop depends on the outer one

This shape is very common. It compares every item with every *later* item.

```python
--8<-- "dsa/u02_counting.py:triangle"
```

??? question "Try it first: count the steps for n = 4"
    `i = 0`: j takes 1, 2, 3 (3 steps). `i = 1`: j takes 2, 3 (2 steps). `i = 2`: j takes 3 (1 step). `i = 3`: no steps.
    Total 3 + 2 + 1 + 0 = 6.

In general, the total is (n − 1) + (n − 2) + … + 1 + 0. This sum equals **n(n − 1) / 2** (lesson 3.2 shows why).

For n = 1000, that is 499,500. This is about half of n², but it still grows like n²: if you double n, the count becomes approximately four times larger.

## Pattern 4: halving

```python
--8<-- "dsa/u02_counting.py:halving"
```

Each step divides `n` by 2 (rounding down), until `n` is 0. How many steps is that?

- From 1,000,000, it takes only **20** steps, because 2²⁰ is a little more than a million.
- In general, the number of halvings is about log₂ n (lesson 3.1 explains logarithms).

This is why binary search (lesson 12.1) is so fast.

## Pattern 5: loops one after another

```python
--8<-- "dsa/u02_counting.py:sequential"
```

Two rules:

- Loops **one after another add**: here, n + n².
- Loops **inside each other multiply**.

When *n* is large, the n² part is much bigger than the n part. For n = 1000, it is 1,000,000 against 1,000.

## Pattern 6: a nested loop that's cheaper than it looks

```python
--8<-- "dsa/u02_counting.py:doubling-inner"
```

There are two loops. But look at what the inner loop really does:

- It runs 1 time, then 2 times, then 4 times, and so on, because `size` doubles each time.
- `size` can double only about log₂ n times before it passes n.

So the total is 1 + 2 + 4 + …, up to the largest power of two that is at most n. This total is **less than 2n**. (Each power of two is larger than all the
smaller powers together, so the whole sum is less than twice the last term.) So this code is linear, not quadratic.

**Two nested loops do not automatically mean n².** Always count what the inner loop really does. You will see this again in lesson 7.2, where a pointer only
moves forward.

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

A single line can hide a loop. Each of these lines costs about n steps by itself (lesson 1.2):

```python
if x in some_list:   # scans the list
total = sum(values)  # visits every value
copy = items[:]      # copies every item
items.pop(0)         # shifts every item
```

So this function looks simple, but it does about n² steps, not n:

```python
def has_duplicate(items):
    for i, x in enumerate(items):
        if x in items[i + 1:]:   # slice copy + scan: about n - i steps
            return True
    return False
```

Why: the loop runs n times. In each pass, `items[i + 1:]` copies the rest of the list, and `in` scans that copy. That is about n − i steps in pass i. Added over
all passes, this is the same sum as Pattern 3, which grows like n².

## Check yourself

??? question "How many times does the body run? `for i in range(n): for j in range(i): ...`"
    0 + 1 + 2 + … + (n − 1) = n(n − 1)/2. This is the same as pattern 3, counted from the other side.

??? question "A loop runs `while n > 1: n = n // 3`. Roughly how many steps for n = 1,000,000?"
    About log₃ 1,000,000, which is between 12 and 13 (3¹² = 531,441 and 3¹³ = 1,594,323). The loop runs 12 times. Division by any constant larger than 1 gives
    a logarithmic count.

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
