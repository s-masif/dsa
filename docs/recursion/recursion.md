# 14.1 Recursion and the call stack

*Core · about 35 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [10.1](../core/stacks.md)*

**You already know** how a stack keeps the most recent unfinished item on top, and how induction proves a
statement for every n from a base case and a step.

**After this lesson you'll be able to** write a recursive function with a correct base case, trace it on the call stack,
explain why it's correct using induction, and avoid Python's recursion limit.

## The problem

Some problems are naturally described in terms of **smaller copies of themselves**: the sum of a list is the first
item plus the sum of the rest; a folder's size is its files plus the sizes of its sub-folders. Writing them as loops
can be awkward. Recursion lets the code say it the same way you'd say it out loud.

## The idea: solve a smaller version, then finish the job

A recursive function has two parts:

1. **Base case:** an input so small the answer is immediate. No recursive call.
2. **Recursive case:** reduce to a *smaller* input, call yourself on it, and combine the result.

```python
--8<-- "dsa/u14_recursion.py:sum-list"
```

## What actually happens: the call stack

Each call gets its own **frame** holding its own local variables (`i` here). A call that's waiting for another call
to return stays on the **call stack**. The most recent call is on top, and it must finish first: last in, first out,
the same stack you met in lesson 10.1.

<div class="stepper" data-trace="recursion-total"></div>

Calls go **down** until the base case, then results come back **up**, each frame doing its addition as it's popped.

## Why it's correct: induction

Use induction on the size of the remaining input (lesson 3.3):

- **Base:** with nothing left, `total` returns 0, the correct sum.
- **Step:** assume `total(nums, i + 1)` correctly returns the sum of `nums[i + 1:]`. Then `nums[i] + total(nums, i + 1)`
  is the sum of `nums[i:]`.

This is the **recursive leap of faith**: when writing the recursive case, *assume the smaller call works* and only
check that you combine it correctly. You don't trace the whole tree in your head.

Every recursive call must move **towards** the base case, or the recursion never ends.

## Cost

- **Time:** count the calls and the work per call. `total` makes n + 1 calls, O(1) each: O(n).
- **Space:** the deepest the stack gets. `total` reaches depth n + 1, so O(n) space even though there's no list.

### Two hidden costs in Python

```python
--8<-- "dsa/u14_recursion.py:reverse-string"
```

Each `s[1:]` copies the rest of the string, so this is O(n²) time, not O(n). Passing an **index** instead of a slice
(as `total` does) avoids the copies.

Python also limits recursion depth (1,000 frames by default) to protect against runaway recursion:

```pycon
>>> import sys
>>> sys.getrecursionlimit()
1000
>>> def depth(n):
...     return 0 if n == 0 else 1 + depth(n - 1)
...
>>> depth(500)
500
>>> try:
...     depth(5000)
... except RecursionError:
...     print("too deep")
...
too deep
```

So for linear chains of 10⁵ items (a long linked list, a path-shaped tree), prefer a loop or an explicit stack. Raising
the limit with `sys.setrecursionlimit` works for moderate depths but can crash the interpreter for very deep ones.

## Recursion that halves: fast power

Recursion shines when the smaller problem is **much** smaller. xⁿ = (x^(n/2))², so compute the half once and square it:

```python
--8<-- "dsa/u14_recursion.py:power"
```

n halves each time: O(log n) calls instead of n multiplications.

## Recursion on nested data

The shape of the code follows the shape of the data. Lists can contain lists; the depth of nesting is one more than
the deepest element:

```python
--8<-- "dsa/u14_recursion.py:max-depth"
```

Trees (Part IV) are the main use of this idea.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Missing or unreachable base case | `RecursionError` |
| Recursive call on an input that's not smaller | Infinite recursion |
| Forgetting to `return` the recursive result | Function returns `None` |
| Slicing in every call | Hidden O(n) copy per call |
| Deep recursion on 10⁵ items | `RecursionError`; use a loop or explicit stack |

## When to reach for it

- The problem is defined in terms of **smaller copies** of itself (sums, nested structures, divide and conquer).
- The data is **recursive**: trees, nested lists, graphs explored depth-first.
- You need to **try all choices** (backtracking, lesson 16.1).

## Practice

--8<-- "practice-14.1.md"

## Quick check

??? question "What are the time and space costs of `power(x, n)`?"
    O(log n) time: n halves on each call. O(log n) space: the stack holds one frame per halving.

??? question "Why does writing the recursive case only require trusting the smaller call?"
    By induction: if the base case is right and each case is right whenever smaller cases are right, then every case
    is right.

<div class="done-box" data-lesson="14.1"></div>
