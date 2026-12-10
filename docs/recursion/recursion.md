# 14.1 Recursion and the call stack

*Core · about 60 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [10.1](../core/stacks.md)*

Some problems describe themselves. The sum of a list is the first item plus the sum of the rest. The size of a folder is
the size of its files plus the sizes of its sub-folders. The number of ways to climb n stairs, one or two steps at a time,
is the number of ways to climb n − 1 stairs plus the number of ways to climb n − 2. Each answer is defined in terms of
*smaller copies of the same question*. Recursion is the programming technique that lets your code say it exactly that way.

Recursion can feel like magic at first: how can a function use itself before it's finished? This lesson takes the magic
out of it in two ways. First we look at what the computer actually does when a function calls itself, which turns out to
be the stack from lesson 10.1. Then we look at why a recursive function is correct, which turns out to be induction from
lesson 3.3. With both in hand, recursion becomes an ordinary tool, and it's the tool behind trees, graphs, backtracking
and dynamic programming in the rest of the handbook.

## The idea: solve a smaller version, then finish the job

Every recursive function has two parts. The *base case* is an input so small that the answer is immediate, with no
recursive call. The *recursive case* reduces the problem to a smaller input, calls the function on that, and uses the
result to finish the job.

```python
--8<-- "dsa/u14_recursion.py:sum-list"
```

Read it the way you'd say it: the total of the list from position i onwards is 0 if there's nothing left, and otherwise
the item at i plus the total from i + 1 onwards. The code is a direct translation of that sentence.

## What actually happens: the call stack

When a function is called, Python creates a *frame* for that call, holding its own local variables (here, its own `i`).
If the call makes another call, the first call is paused, its frame waits, and a new frame is created on top. The most
recent call is on top and must finish first. That's the stack of lesson 10.1, last in, first out, and it's called the
*call stack*.

<div class="stepper" data-trace="recursion-total"></div>

So a recursive computation has two phases. On the way *down*, calls are made with smaller and smaller inputs until a base
case is reached. On the way *up*, results come back, and each paused frame does its share of the work (here, one
addition) as it finishes and leaves the stack.

## Why it's correct: induction, and the leap of faith

To convince yourself that `total` is right, use induction on the size of the remaining input. The base case: with nothing
left, `total` returns 0, which is the correct sum. The step: assume `total(nums, i + 1)` returns the correct sum of
`nums[i + 1:]`. Then `nums[i] + total(nums, i + 1)` is the correct sum of `nums[i:]`. Since the base case is right, and
each case is right whenever the smaller one is, every case is right.

This gives you a practical rule for *writing* recursion, often called the recursive leap of faith. When you write the
recursive case, *assume* that the call on the smaller input works, and only check that you combine its result correctly.
Don't try to trace the whole chain of calls in your head; that's what makes recursion feel confusing. Check the base case,
check one step, and trust the induction.

There's one condition the leap of faith depends on: every recursive call must move *towards* a base case. If a call can
be made on an input that isn't smaller, the recursion never ends.

## What recursion costs

The time is the number of calls times the work done in each one. `total` makes n + 1 calls with O(1) work each, so O(n).

The memory is easy to forget: it's the *deepest* the call stack gets, because every paused frame takes space. `total`
reaches a depth of n + 1, so it uses O(n) memory even though it builds no list.

Two hidden costs are specific to Python. The first is slicing. This version of string reversal looks innocent:

```python
--8<-- "dsa/u14_recursion.py:reverse-string"
```

But each `s[1:]` copies the rest of the string, so the total work is n + (n − 1) + … + 1, which is O(n²), not O(n).
Passing an index instead of a slice, as `total` does, avoids the copies.

The second is depth. Python limits how deep the call stack may grow, 1,000 frames by default, to protect against runaway
recursion:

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

So when the recursion is a long chain, such as walking a linked list of 100,000 nodes or a tree shaped like a path, prefer
a loop or an explicit stack. Raising the limit with `sys.setrecursionlimit` works for moderate depths, but for very deep
recursion it can crash the interpreter itself, so don't rely on it.

## The kinds of recursion

Recursive functions differ mainly in how they shrink the problem and how many calls each one makes. Knowing the shape
tells you the cost.

### Shrink by one: a chain

`total` reduces the problem by one item each time, so the calls form a chain of length n. This is the simplest kind and
usually could be a loop, but it's the natural way to write many linked-list and string functions.

### Shrink by half

When the smaller problem is *much* smaller, recursion becomes powerful. To compute xⁿ, notice that xⁿ = (x^(n/2))², so
compute the half power once and square it, with one extra x when n is odd:

```python
--8<-- "dsa/u14_recursion.py:power"
```

n halves on every call, so there are O(log n) calls instead of n multiplications. Binary search (lesson 12) can be written
the same way.

### Several calls: a tree of calls

Some functions call themselves more than once. The Fibonacci numbers, where each is the sum of the two before it, are the
classic example. Each call makes two more, so the calls form a tree, and the cost can grow very fast. Lesson 14.2 shows how
to measure it, and lesson 27.1 shows how to tame it by remembering answers you've already computed.

### Following the shape of the data

The most natural use of recursion is on data that is itself recursive. A list can contain lists, which can contain lists.
The nesting depth is one more than the deepest item inside:

```python
--8<-- "dsa/u14_recursion.py:max-depth"
```

Trees are the main example of recursive data, and Part IV is built on this idea: the code's shape follows the data's
shape.

### Trying every choice

When a problem asks for every arrangement or every subset, recursion explores the choices one at a time and undoes each
one before trying the next. That's backtracking, in lesson 16.1.

## Spotting it in a problem

Recursion fits when the problem is defined in terms of **smaller copies** of itself, when the data is **recursive** (trees,
nested lists, graphs explored depth-first), or when you need to **try every choice**. A practical test: can you finish the
sentence "the answer for this input is … the answer for a smaller input …"? If you can, you have the recursive case, and
the base case is whatever input is too small to shrink.

## Worked problems

### LeetCode 509 · Fibonacci Number (Easy)

Return the n-th Fibonacci number, where F(0) = 0, F(1) = 1, and every later number is the sum of the two before it.

The definition *is* a recursive function: base cases for 0 and 1, and a recursive case that adds the two previous
results. Written directly, though, it's very slow, because F(n − 1) and F(n − 2) both recompute F(n − 3), and so on all the
way down, so the number of calls grows exponentially (lesson 14.2 counts them). The fix is to remember each answer the first
time it's computed. In Python, the `lru_cache` decorator does that for you:

```python
--8<-- "dsa/u14_recursion.py:fib-memo"
```

With the cache, each F(k) is computed once, so there are O(n) calls in total, and the stack is O(n) deep. A loop that keeps
the last two numbers does the same in O(1) memory; the tests compare the cached version with exactly that loop. This
problem is the doorway to dynamic programming, which lesson 27.1 opens properly.

### LeetCode 50 · Pow(x, n) (Medium)

Compute x to the power n, where n can be negative and as large as about two billion in size. Multiplying n times is too
slow, so this is the halving recursion from above, with one extra case: a negative power. x to the power −n is 1 divided by
x to the power n, so handle the sign first and then use the halving function.

```python
--8<-- "dsa/worked/l14_1.py:lc50"
```

The recursion depth is about log₂ of |n|, around 31 for the largest inputs, so the recursion limit is no concern. The time is
O(log |n|). The answers are floating-point numbers, so the tests compare them within a small tolerance, against Python's own
`**`. (In languages with fixed-size integers, negating the smallest possible n overflows, which is a classic trap in this
problem; Python's integers don't have that problem.)

### LeetCode 24 · Swap Nodes in Pairs (Medium)

Given a linked list, swap every two neighbouring nodes and return the new head, by changing links, not values. `[1,2,3,4]`
becomes `[2,1,4,3]`, and `[1,2,3]` becomes `[2,1,3]`.

This is a good place to practise the leap of faith. Describe the answer recursively: swap the first two nodes, and then the
rest of the list is the same problem on a shorter list. So, if there are at least two nodes, call the function on the list
that starts at the third node and *trust* it to return that part already swapped. Then make the first node point to that
result, make the second node point to the first, and return the second node as the new head. If there are fewer than two
nodes, there's nothing to swap.

```python
--8<-- "dsa/worked/l14_1.py:lc24"
```

Each call handles one pair, so there are about n/2 calls: O(n) time and O(n) stack depth. An iterative version with a dummy
node uses O(1) memory and is the better choice for very long lists, because of the recursion limit; it's a good exercise to
write after this one. The tests compare the function with swapping neighbouring values in a Python list.

## Mistakes people make

A missing or unreachable base case gives `RecursionError`. A recursive call on an input that isn't smaller recurses forever.
Forgetting to `return` the recursive result makes the function return `None`. Slicing in every call adds a hidden O(n) copy
per call. And deep recursion over 100,000 items hits Python's limit; use a loop or an explicit stack instead.

## Practice

--8<-- "practice-14.1.md"

## Check yourself

??? question "What are the time and memory costs of `power(x, n)`?"
    O(log n) time, because n halves on each call, and O(log n) memory, because the stack holds one frame per halving.

??? question "Why does writing the recursive case only require trusting the smaller call?"
    By induction: if the base case is right, and each case is right whenever the smaller cases are right, then every case
    is right.

??? question "Why does `reversed_string` take O(n²) time even though it makes only n calls?"
    Each call slices `s[1:]`, which copies the rest of the string, so the calls copy n, n − 1, …, 1 characters.

## Follow-ups interviewers ask

??? question "What happens if the recursion is 100,000 levels deep in Python?"
    It hits the recursion limit (1,000 by default) and raises RecursionError. Raise the limit carefully, or rewrite the recursion with an explicit stack
    or a loop.

??? question "Can every recursive function be written as a loop?"
    Yes, by keeping your own stack of the work still to do. Tail-recursive functions, where the call is the last thing done, become simple loops.

??? question "How does Pow(x, n) handle a negative n?"
    x^(−n) = 1 / x^n, so compute the power for −n and take the reciprocal. The halving recursion stays O(log n).
<div class="done-box" data-lesson="14.1"></div>
