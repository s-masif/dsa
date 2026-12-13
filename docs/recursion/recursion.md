# 14.1 Recursion and the call stack

*Core · about 60 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [10.1](../core/stacks.md)*

Some problems describe themselves:

- The sum of a list is the first item plus the sum of the rest.
- The size of a folder is the size of its files plus the sizes of its sub-folders.
- The number of ways to climb n stairs, one or two steps at a time, is the number of ways to climb n − 1 stairs plus the number of ways to climb n − 2.

Each answer is defined in terms of *smaller copies of the same question*. *Recursion* is the programming technique that lets your code say it in exactly that
way: a function that calls itself.

Recursion can feel like magic at first. How can a function use itself before it is finished? This lesson takes the magic out of it in two ways:

1. We look at what the computer actually does when a function calls itself. It is the stack of lesson 10.1.
2. We look at why a recursive function is correct. It is induction, from lesson 3.3.

With both, recursion becomes an ordinary tool. It is the tool behind trees, graphs, backtracking and dynamic programming in the rest of the handbook.

## The idea: solve a smaller version, then finish the job

Every recursive function has two parts:

- **The *base case*:** an input so small that the answer is immediate, with no recursive call.
- **The *recursive case*:** it reduces the problem to a smaller input, calls the function on that, and uses the result to finish the job.

```python
--8<-- "dsa/u14_recursion.py:sum-list"
```

Read it the way that you would say it: the total of the list from position i onwards is 0 if nothing is left; otherwise, it is the item at i plus the total from
i + 1 onwards. The code is a direct translation of that sentence.

## What actually happens: the call stack

When a function is called, Python makes a *frame* for that call. The frame holds the call's own local variables (here, its own `i`).

If the call makes another call:

1. The first call is paused, and its frame waits.
2. A new frame is put on top.
3. The most recent call is on top, and it must finish first.

That is the stack of lesson 10.1: last in, first out. It is called the *call stack*.

<div class="stepper" data-trace="recursion-total"></div>

So a recursive calculation has two phases:

- **On the way *down*,** calls are made with smaller and smaller inputs, until a base case is reached.
- **On the way *up*,** results come back. Each paused frame does its share of the work (here, one addition) as it finishes and leaves the stack.

## Why it's correct: induction, and the leap of faith

To be sure that `total` is correct, use induction on the size of the remaining input:

- **The base case:** with nothing left, `total` returns 0. That is the correct sum.
- **The step:** assume that `total(nums, i + 1)` returns the correct sum of `nums[i + 1:]`. Then `nums[i] + total(nums, i + 1)` is the correct sum of `nums[i:]`.

The base case is correct, and each case is correct whenever the smaller one is. So every case is correct.

This gives you a practical rule for *writing* recursion. It is often called the *recursive leap of faith*:

> When you write the recursive case, *assume* that the call on the smaller input works. Only check that you combine its result correctly.

Do not try to trace the whole chain of calls in your head. That is what makes recursion feel confusing. Check the base case, check one step, and trust the induction.

**The leap of faith depends on one condition:** every recursive call must move *towards* a base case. If a call can be made on an input that is not smaller, the recursion
never ends.

## What recursion costs

**Time** is the number of calls times the work done in each one. `total` makes n + 1 calls with O(1) work each, so it is O(n).

**Memory** is easy to forget. It is the *deepest* that the call stack gets, because every paused frame takes space. `total` reaches a depth of n + 1. So it uses O(n) memory,
even though it builds no list.

Two hidden costs are specific to Python.

**1. Slicing.** This version of string reversal looks innocent:

```python
--8<-- "dsa/u14_recursion.py:reverse-string"
```

But each `s[1:]` copies the rest of the string. So the total work is n + (n − 1) + … + 1, which is O(n²), not O(n). Passing an index instead of a slice, as `total` does,
avoids the copies.

**2. Depth.** Python limits how deep the call stack can grow: 1,000 frames by default. This protects against recursion that never stops.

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

So when the recursion is a long chain, use a loop or an explicit stack instead. Examples: walking a linked list of 100,000 nodes, or a tree shaped like a path.

Raising the limit with `sys.setrecursionlimit` works for moderate depths. But for very deep recursion, it can crash the interpreter itself. So do not rely on it.

## The kinds of recursion

Recursive functions differ mainly in two ways: how they make the problem smaller, and how many calls each one makes. Knowing the shape tells you the cost.

### Shrink by one: a chain

`total` reduces the problem by one item each time. So the calls form a chain of length n. This is the simplest kind. Usually it could be a loop, but it is the natural way to
write many linked-list and string functions.

### Shrink by half

When the smaller problem is *much* smaller, recursion becomes powerful. Take xⁿ. Notice that xⁿ = (x^(n/2))². So:

1. Calculate the half power once.
2. Square it.
3. Multiply by one extra x when n is odd.

```python
--8<-- "dsa/u14_recursion.py:power"
```

n halves on every call. So there are O(log n) calls, instead of n multiplications. Binary search (lesson 12) can be written in the same way.

### Several calls: a tree of calls

Some functions call themselves more than once. The classic example is the Fibonacci numbers, where each number is the sum of the two before it. Each call makes two more, so
the calls form a tree, and the cost can grow very fast.

- Lesson 14.2 shows how to measure it.
- Lesson 27.1 shows how to control it, by remembering answers that you have already calculated.

### Following the shape of the data

The most natural use of recursion is on data that is itself recursive. A list can contain lists, which can contain lists. The nesting depth is one more than the deepest item
inside:

```python
--8<-- "dsa/u14_recursion.py:max-depth"
```

Trees are the main example of recursive data. Part IV is built on this idea: the shape of the code follows the shape of the data.

### Trying every choice

When a problem asks for every arrangement or every subset, recursion explores the choices one at a time. It undoes each choice before it tries the next one. That is
backtracking, in lesson 16.1.

## Spotting it in a problem

Recursion fits when one of these is true:

- the problem is defined in terms of **smaller copies** of itself;
- the data is **recursive** (trees, nested lists, graphs explored depth-first);
- you need to **try every choice**.

**A practical test:** can you finish the sentence "the answer for this input is … the answer for a smaller input …"? If you can, you have the recursive case. The base case is
whatever input is too small to make smaller.

## Worked problems

### LeetCode 509 · Fibonacci Number (Easy)

Return the n-th Fibonacci number, where F(0) = 0, F(1) = 1, and every later number is the sum of the two before it.

**The definition *is* a recursive function:** base cases for 0 and 1, and a recursive case that adds the two previous results.

**But written directly, it is very slow.** F(n − 1) and F(n − 2) both calculate F(n − 3) again, and so on all the way down. So the number of calls grows exponentially (lesson
14.2 counts them).

**The fix:** remember each answer the first time that it is calculated. In Python, the `lru_cache` decorator does that for you:

```python
--8<-- "dsa/u14_recursion.py:fib-memo"
```

**Cost.** With the cache, each F(k) is calculated once. So there are O(n) calls in total, and the stack is O(n) deep.

A loop that keeps the last two numbers does the same in O(1) memory. The tests compare the cached version with exactly that loop.

This problem is the door to dynamic programming, which lesson 27.1 opens properly.

### LeetCode 50 · Pow(x, n) (Medium)

Calculate x to the power n, where n can be negative, and as large as about two billion in size.

Multiplying n times is too slow. So this is the halving recursion from above, with one extra case: a negative power.

1. x to the power −n is 1 divided by x to the power n.
2. So handle the sign first.
3. Then use the halving function.

```python
--8<-- "dsa/worked/l14_1.py:lc50"
```

**Cost.** The recursion depth is about log₂ of |n|: around 31 for the largest inputs. So the recursion limit is not a problem. The time is O(log |n|).

The answers are floating-point numbers. So the tests compare them with Python's own `**`, within a small tolerance.

**A classic trap:** in languages with fixed-size integers, negating the smallest possible n overflows. Python's integers do not have that problem.

### LeetCode 24 · Swap Nodes in Pairs (Medium)

Given a linked list, swap every two neighbouring nodes and return the new head. Do it by changing links, not values. `[1,2,3,4]` becomes `[2,1,4,3]`, and `[1,2,3]` becomes
`[2,1,3]`.

**This is a good place to practise the leap of faith.** Describe the answer recursively: swap the first two nodes, and then the rest of the list is the same problem on a
shorter list.

If there are at least two nodes:

1. Call the function on the list that starts at the third node. *Trust* it to return that part already swapped.
2. Make the first node point to that result.
3. Make the second node point to the first.
4. Return the second node as the new head.

If there are fewer than two nodes, there is nothing to swap.

```python
--8<-- "dsa/worked/l14_1.py:lc24"
```

**Cost.** Each call handles one pair. So there are about n/2 calls: O(n) time and O(n) stack depth.

An iterative version with a dummy node uses O(1) memory. It is the better choice for very long lists, because of the recursion limit. It is a good exercise to write after this
one.

The tests compare the function with swapping neighbouring values in a Python list.

## Mistakes people make

1. **A missing or unreachable base case.** It gives `RecursionError`.
2. **A recursive call on an input that is not smaller.** It recurses forever.
3. **Forgetting to `return` the recursive result.** The function then returns `None`.
4. **Slicing in every call.** It adds a hidden O(n) copy to each call.
5. **Deep recursion over 100,000 items.** It hits Python's limit. Use a loop or an explicit stack instead.

## Practice

--8<-- "practice-14.1.md"

## Check yourself

??? question "What are the time and memory costs of `power(x, n)`?"
    O(log n) time, because n halves on each call. O(log n) memory, because the stack holds one frame for each halving.

??? question "Why does writing the recursive case only require trusting the smaller call?"
    By induction: if the base case is correct, and each case is correct whenever the smaller cases are correct, then every case is correct.

??? question "Why does `reversed_string` take O(n²) time even though it makes only n calls?"
    Each call slices `s[1:]`, which copies the rest of the string. So the calls copy n, n − 1, …, 1 characters.

## Follow-ups interviewers ask

??? question "What happens if the recursion is 100,000 levels deep in Python?"
    It hits the recursion limit (1,000 by default) and raises RecursionError. Raise the limit carefully, or write the recursion again with an explicit stack or a loop.

??? question "Can every recursive function be written as a loop?"
    Yes, by keeping your own stack of the work that is still to do. Tail-recursive functions, where the call is the last thing done, become simple loops.

??? question "How does Pow(x, n) handle a negative n?"
    x^(−n) = 1 / x^n. So calculate the power for −n, and take the reciprocal. The halving recursion stays O(log n).
<div class="done-box" data-lesson="14.1"></div>
