# 14.2 Recursion trees and their cost

*Core · about 45 minutes · builds on [3.2](../foundations/sums.md), [14.1](recursion.md)*

In the last lesson, most recursive functions made a single recursive call, so the calls formed a chain and the cost was easy
to see. Many recursive functions make two or more calls, and then the calls branch out like a family tree. The cost of such
a function can be modest or astronomical, and the code alone often doesn't tell you which. This lesson gives you a way to
see it: draw the calls as a tree, and read the cost off the tree.

The same drawing also reveals the single most common reason recursive code is slow, which is solving the same smaller
problem over and over, and it shows the cure, which is to remember answers. That cure is the first step into dynamic
programming.

## A function that is mysteriously slow

The Fibonacci numbers are F(0) = 0, F(1) = 1, and F(n) = F(n − 1) + F(n − 2). The definition translates directly into code:

```python
--8<-- "dsa/u14_recursion.py:fib-naive"
```

It's correct, but `fib_naive(40)` takes many seconds on a typical laptop, and `fib_naive(60)` would take longer than you're
willing to wait. Nothing in the code looks expensive. Each call does one addition. So where does the time go?

## The idea: draw every call as a node

Draw each call as a node, and give it one child for each call it makes. Here are the top levels for n = 5:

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

Already you can see the problem: `f(3)` appears twice and `f(2)` three times, and further down the repetition gets much
worse. The total number of calls made by `fib_naive(n)` is exactly 2·F(n + 1) − 1, which grows by a factor of about 1.618
for every step of n. That's *exponential* growth. For n = 30 it's 2,692,537 calls (the tests check both facts).

## Reading the cost from a recursion tree

The rule is simple: the total work is the sum, over all the nodes in the tree, of the work done at each node. The memory is
the depth of the tree, because the call stack holds one path from the root down at a time.

A few shapes come up so often that it's worth knowing their costs by heart. One call on n − 1 gives a chain of n calls, like
`total` in lesson 14.1. One call on n / 2 gives about log n calls, like fast power and binary search. Two calls on n − 1
gives about 2ⁿ calls, like listing all subsets; two calls on n − 1 and n − 2 gives about 1.6ⁿ, like naive Fibonacci. Two calls
on n / 2, with O(n) work at each node, gives O(n log n) in total, because each of the log n levels does O(n) work; that's merge
sort in lesson 15.1. And two calls on n / 2 with only O(1) work at each node gives O(n), because the number of nodes doubles
each level: 1 + 2 + 4 + … + n is less than 2n.

When a recurrence doesn't fit any of these, drawing the first three levels and adding up each level usually reveals the
pattern. Lesson 15.2 turns that habit into a formula, the Master theorem.

## The fix: remember answers

The Fibonacci tree has an enormous number of nodes, but only n + 1 *different* ones: f(0), f(1), …, f(n). All the rest are
repeats. So store each answer the first time it's computed and look it up after that. This is called *memoization*. Python's
`functools.lru_cache` adds it to any function whose arguments are hashable:

```python
--8<-- "dsa/u14_recursion.py:fib-memo"
```

Now each f(k) is computed once, and every repeat is a dictionary lookup. The tree collapses to a chain of n + 1 real calls:
**O(n) time and O(n) memory**. `fib_memo(90)` returns instantly.

This is the first step of *dynamic programming*, which lesson 27.1 develops properly. But note the condition: memoization only
helps when subproblems *repeat*. In merge sort, every call works on a different part of the list, so a cache would store
answers that are never asked for again.

## The kinds of recursion trees

Looking at a recursion tree, the two questions to ask are how many children each node has and how much smaller each child's
problem is. Their combination puts the function into one of a few families.

**Chains** have one child per node. Their cost is the depth times the work per node, and their danger is Python's recursion
limit, not time.

**Halving trees** have one child, half the size. They're shallow, O(log n) levels, and usually very fast.

**Divide-and-conquer trees** have two or more children, each a fraction of the size, with all children different. The cost
depends on the work per node and is found by adding up the levels. Merge sort, quicksort and many tree algorithms live here.

**Overlapping trees** have several children whose subproblems repeat, like Fibonacci. Without a cache they're exponential;
with a cache their cost is the number of *distinct* subproblems times the work per subproblem. That count is the key number
in every dynamic programming problem.

**Exhaustive trees** have one child per possible choice, and the subproblems genuinely differ because each path through the
tree is a different combination. Listing all subsets or all permutations is like this. Their cost is exponential because the
*output* is exponential, and no cache can help. That's backtracking, in lesson 16.1.

## Spotting it in a problem

You'll use this lesson whenever you analyse a recursive solution, and especially when a recursive solution is correct but
times out. If it times out, draw the first few levels. If the same arguments appear more than once, add a cache. If they
don't, the tree is genuinely big, and you need a different idea, such as pruning the search (lesson 16.1) or a smarter
recurrence.

## Worked problems

### LeetCode 70 · Climbing Stairs (Easy)

You're climbing a staircase of n steps and can climb 1 or 2 steps at a time. In how many different ways can you reach the top?

Think about the *last* move. It was either a single step from stair n − 1 or a double step from stair n − 2. Every way of
reaching the top falls into exactly one of those two groups, so the number of ways to reach n is the number of ways to reach
n − 1 plus the number of ways to reach n − 2. That's the Fibonacci recurrence again, with base cases ways(0) = 1 (standing at
the bottom, there's one way: do nothing) and ways(1) = 1.

Written as plain recursion, it has the same exponential tree as `fib_naive`, and LeetCode's n can be 45, which would mean
billions of calls. With a cache, there are only n + 1 distinct subproblems.

```python
--8<-- "dsa/worked/l14_2.py:lc70"
```

O(n) time and O(n) memory. A loop that keeps only the last two values uses O(1) memory, and lesson 27.2 shows how to turn the
cached recursion into that loop step by step. The tests compare the function with counting every sequence of 1s and 2s that
adds up to n.

### LeetCode 1137 · N-th Tribonacci Number (Easy)

The Tribonacci numbers start with T(0) = 0, T(1) = 1, T(2) = 1, and each later one is the sum of the three before it. Return
T(n) for n up to 37.

Now each node in the recursion tree has *three* children, so the uncached tree is even worse than Fibonacci's. Counting the
calls for the uncached version gives 128,287 calls for n = 20 and over 56 million for n = 30, and each step multiplies the
count by about 1.84. But there are still only n + 1 distinct subproblems, so the cache brings it down to O(n) again.

```python
--8<-- "dsa/worked/l14_2.py:lc1137"
```

The lesson of the two problems together: the number of *children* decides how fast an uncached tree explodes, but the number of
*distinct* subproblems decides the cost once you add a cache. For both problems that number is n + 1. The tests compare the
function with a loop that keeps the last three values.

## Mistakes people make

Caching a function whose result depends on something other than its arguments, such as a global list that changes, returns
stale answers. Using `lru_cache` with list arguments fails, because lists can't be hashed; pass tuples or positions instead.
And assuming "recursive means slow" leads people to throw away good solutions: `power` is recursive and fast. Look at the
tree.

## Practice

--8<-- "practice-14.2.md"

## Check yourself

??? question "How many calls does `fib_naive(4)` make? Check against 2·F(5) − 1."
    F(5) = 5, so 2·5 − 1 = 9 calls: f(4), f(3), f(2), f(1), f(0), f(1), f(2), f(1), f(0).

??? question "A function calls itself twice on n / 2 and does O(1) other work. How many calls in total?"
    Level k has 2ᵏ calls and there are about log₂ n levels, so about 1 + 2 + 4 + … + n, which is less than 2n: O(n).

??? question "Why doesn't a cache speed up merge sort?"
    Each call works on a different part of the list, so no subproblem is ever asked for twice.

## Follow-ups interviewers ask

??? question "How do you find the cost of a recursion from its tree?"
    Add the work done at each level of the tree. If every level does about the same work, multiply by the number of levels; if levels shrink or grow
    geometrically, the biggest level dominates.

??? question "Why is plain recursive Fibonacci exponential?"
    Each call makes two more, and the same values are recomputed again and again, so the tree has about φⁿ nodes. Memoizing (lesson 27.1) makes it O(n).

??? question "How much memory does a recursion use?"
    Its maximum depth times the memory of one call, not the total number of calls, because only one path of the tree is on the stack at a time.
<div class="done-box" data-lesson="14.2"></div>
