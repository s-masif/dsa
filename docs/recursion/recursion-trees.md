# 14.2 Recursion trees and their cost

*Core · about 45 minutes · builds on [3.2](../foundations/sums.md), [14.1](recursion.md)*

In lesson 14.1, most recursive functions made a single recursive call. So the calls formed a chain, and the cost was easy to see.

Many recursive functions make two or more calls. Then the calls branch out like a family tree. The cost of such a function can be small or enormous, and often the
code alone does not tell you which. This lesson gives you a way to see it: **draw the calls as a tree, and read the cost from the tree.**

The same drawing also shows the most common reason why recursive code is slow: it solves the same smaller problem again and again. And it shows the cure: remember
answers. That cure is the first step into dynamic programming.

## A function that is mysteriously slow

The Fibonacci numbers are F(0) = 0, F(1) = 1, and F(n) = F(n − 1) + F(n − 2). The definition goes directly into code:

```python
--8<-- "dsa/u14_recursion.py:fib-naive"
```

It is correct. But `fib_naive(40)` takes many seconds on a typical laptop, and `fib_naive(60)` would take longer than you would wait. Nothing in the code looks expensive:
each call does one addition. So where does the time go?

## The idea: draw every call as a node

Draw each call as a node. Give it one child for each call that it makes. Here are the top levels for n = 5:

```mermaid
flowchart TB
  A["f(5)"] --> B["f(4)"]
  A --> C["f(3)"]
  B --> D["f(3)"]
  B --> E["f(2)"]
  C --> F["f(2)"]
  C --> G["f(1)"]
  D --> H["f(2)"]
  D --> I["f(1)"]
```

You can already see the problem: `f(3)` appears twice, and `f(2)` three times. Further down, the repetition gets much worse.

- The total number of calls made by `fib_naive(n)` is exactly 2·F(n + 1) − 1.
- That number grows by a factor of about 1.618 for every step of n. That is *exponential* growth.
- For n = 30, it is 2,692,537 calls.

(The tests check both facts.)

## Reading the cost from a recursion tree

**The rule is simple:**

- **Total work** is the sum, over all the nodes in the tree, of the work done at each node.
- **Memory** is the depth of the tree, because the call stack holds one path from the root downwards at a time.

Some shapes come up so often that it is worth knowing their costs by heart:

| Calls at each node | Work at each node | Total | Example |
| --- | --- | --- | --- |
| one call on n − 1 | O(1) | a chain of n calls | `total` in lesson 14.1 |
| one call on n / 2 | O(1) | about log n calls | fast power, binary search |
| two calls on n − 1 | O(1) | about 2ⁿ calls | listing all subsets |
| two calls, on n − 1 and n − 2 | O(1) | about 1.6ⁿ calls | naive Fibonacci |
| two calls on n / 2 | O(n) | O(n log n): each of the log n levels does O(n) work | merge sort, lesson 15.1 |
| two calls on n / 2 | O(1) | O(n): the number of nodes doubles each level, and 1 + 2 + 4 + … + n is less than 2n | |

When a recurrence does not fit any of these, draw the first three levels and add up each level. That usually shows the pattern. Lesson 15.2 changes that habit into a
formula, the Master theorem.

## The fix: remember answers

The Fibonacci tree has an enormous number of nodes, but only n + 1 *different* ones: f(0), f(1), …, f(n). All the rest are repeats.

So store each answer the first time that it is calculated, and look it up after that. This is called *memoization*. Python's `functools.lru_cache` adds it to any function
whose arguments are hashable:

```python
--8<-- "dsa/u14_recursion.py:fib-memo"
```

Now each f(k) is calculated once, and every repeat is a dictionary lookup. The tree collapses to a chain of n + 1 real calls: **O(n) time and O(n) memory**. `fib_memo(90)`
returns immediately.

This is the first step of *dynamic programming*, which lesson 27.1 develops properly.

**But note the condition:** memoization only helps when subproblems *repeat*. In merge sort, every call works on a different part of the list. So a cache would store answers
that are never asked for again.

## The kinds of recursion trees

When you look at a recursion tree, ask two questions:

1. How many children does each node have?
2. How much smaller is each child's problem?

Their combination puts the function into one of a few families:

| Family | Shape | Cost |
| --- | --- | --- |
| **Chains** | one child for each node | depth × work for each node. The danger is Python's recursion limit, not time. |
| **Halving trees** | one child, half the size | shallow: O(log n) levels. Usually very fast. |
| **Divide-and-conquer trees** | two or more children, each a fraction of the size, all different | depends on the work at each node; found by adding up the levels. Merge sort, quicksort and many tree algorithms are here. |
| **Overlapping trees** | several children whose subproblems repeat, like Fibonacci | exponential without a cache. With a cache: the number of *distinct* subproblems × the work for each subproblem. That count is the key number in every dynamic programming problem. |
| **Exhaustive trees** | one child for each possible choice; the subproblems really differ, because each path is a different combination | exponential, because the *output* is exponential. No cache can help. Listing all subsets or all permutations; that is backtracking, in lesson 16.1. |

## Spotting it in a problem

You will use this lesson whenever you analyse a recursive solution. It is most useful when a recursive solution is correct but too slow:

1. Draw the first few levels.
2. If the same arguments appear more than once, add a cache.
3. If they do not, the tree really is big, and you need a different idea. Examples: pruning the search (lesson 16.1), or a better recurrence.

## Worked problems

### LeetCode 70 · Climbing Stairs (Easy)

You are climbing a staircase of n steps, and you can climb 1 or 2 steps at a time. In how many different ways can you reach the top?

**Think about the *last* move.** It was one of two kinds:

- a single step from stair n − 1;
- a double step from stair n − 2.

Every way of reaching the top is in exactly one of those two groups. So the number of ways to reach n is the number of ways to reach n − 1, plus the number of ways to reach
n − 2. That is the Fibonacci recurrence again, with these base cases:

- ways(0) = 1: standing at the bottom, there is one way, which is to do nothing;
- ways(1) = 1.

Written as plain recursion, it has the same exponential tree as `fib_naive`. LeetCode's n can be 45, which would mean billions of calls. With a cache, there are only n + 1
distinct subproblems.

```python
--8<-- "dsa/worked/l14_2.py:lc70"
```

**Cost.** O(n) time and O(n) memory.

A loop that keeps only the last two values uses O(1) memory. Lesson 27.2 shows how to change the cached recursion into that loop, step by step.

The tests compare the function with counting every sequence of 1s and 2s that adds up to n.

### LeetCode 1137 · N-th Tribonacci Number (Easy)

The Tribonacci numbers start with T(0) = 0, T(1) = 1, T(2) = 1. Each later one is the sum of the three before it. Return T(n) for n up to 37.

Now each node in the recursion tree has *three* children. So the tree without a cache is even worse than Fibonacci's:

- 128,287 calls for n = 20;
- over 56 million calls for n = 30;
- each step multiplies the count by about 1.84.

But there are still only n + 1 distinct subproblems. So the cache brings it down to O(n) again.

```python
--8<-- "dsa/worked/l14_2.py:lc1137"
```

**The lesson of the two problems together:**

- the number of *children* decides how fast a tree without a cache explodes;
- the number of *distinct* subproblems decides the cost when you add a cache. For both problems, that number is n + 1.

The tests compare the function with a loop that keeps the last three values.

## Mistakes people make

1. **Caching a function whose result depends on something other than its arguments,** such as a global list that changes. It returns old, wrong answers.
2. **Using `lru_cache` with list arguments.** It fails, because lists cannot be hashed. Pass tuples or positions instead.
3. **Assuming that "recursive means slow".** That leads people to throw away good solutions: `power` is recursive and fast. Look at the tree.

## Practice

--8<-- "practice-14.2.md"

## Check yourself

??? question "How many calls does `fib_naive(4)` make? Check against 2·F(5) − 1."
    F(5) = 5, so 2·5 − 1 = 9 calls: f(4), f(3), f(2), f(1), f(0), f(1), f(2), f(1), f(0).

??? question "A function calls itself twice on n / 2 and does O(1) other work. How many calls in total?"
    Level k has 2ᵏ calls, and there are about log₂ n levels. So the total is about 1 + 2 + 4 + … + n, which is less than 2n: O(n).

??? question "Why doesn't a cache speed up merge sort?"
    Each call works on a different part of the list. So no subproblem is ever asked for twice.

## Follow-ups interviewers ask

??? question "How do you find the cost of a recursion from its tree?"
    Add the work done at each level of the tree. If every level does about the same work, multiply by the number of levels. If the levels shrink or grow
    geometrically, the biggest level is the most important.

??? question "Why is plain recursive Fibonacci exponential?"
    Each call makes two more, and the same values are calculated again and again. So the tree has about φⁿ nodes. Memoizing (lesson 27.1) makes it O(n).

??? question "How much memory does a recursion use?"
    Its maximum depth times the memory of one call, not the total number of calls. That is because only one path of the tree is on the stack at a time.
<div class="done-box" data-lesson="14.2"></div>
