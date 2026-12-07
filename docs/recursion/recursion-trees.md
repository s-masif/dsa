# 14.2 Recursion trees and their cost

*Core · about 30 minutes · builds on [14.1](recursion.md), [3.2](../foundations/sums.md)*

**You already know** how to write and trace a recursive function that makes one recursive call.

**After this lesson you'll be able to** draw the recursion tree of a function that makes several calls, count its
calls, see when the same subproblem is solved again and again, and fix that with a cache.

## The problem

Fibonacci numbers: F(0) = 0, F(1) = 1, F(n) = F(n − 1) + F(n − 2). The definition translates directly:

```python
--8<-- "dsa/u14_recursion.py:fib-naive"
```

It works, but `fib_naive(40)` takes many seconds. Why?

## The idea: draw every call as a node

Each call becomes a node; its children are the calls it makes. For n = 5:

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

(Only the top levels are drawn.) `f(3)` is computed twice, `f(2)` three times, and the repetition doubles with each
level. The total number of calls for `fib_naive(n)` is exactly 2·F(n + 1) − 1, which grows like 1.618ⁿ: **exponential**.
For n = 30 that's 2,692,537 calls (both facts are checked by the tests).

## Reading cost from a recursion tree

**Total work = sum over all nodes of the work done at that node.** Two quick rules:

| Shape | Calls | Example |
| --- | --- | --- |
| One call on n − 1 | n | `total` (14.1) |
| One call on n / 2 | log n | `power` (14.1), binary search |
| Two calls on n − 1 (or n − 1 and n − 2) | about 2ⁿ (or 1.6ⁿ) | naive Fibonacci, all subsets |
| Two calls on n / 2, O(n) work each level | n log n | merge sort (15.1) |

The depth of the tree is the stack space used.

## The fix: remember answers (memoization)

The tree has only n + 1 *different* nodes: f(0) … f(n). Store each answer the first time it's computed and reuse it.
Python's `functools.lru_cache` does this for any function whose arguments are hashable:

```python
--8<-- "dsa/u14_recursion.py:fib-memo"
```

Now each f(k) is computed once: **O(n) time, O(n) space.** `fib_memo(90)` returns instantly.

This is the first step of **dynamic programming** (lesson 27.1). Memoization only helps when subproblems
**repeat**. Merge sort's subproblems are all different, so caching wouldn't help there.

## Common mistakes

- Caching a function whose result depends on something other than its arguments (a global list that changes).
- Using `lru_cache` with list arguments: lists are unhashable; pass tuples or indices.
- Assuming "it's recursive, so it's slow": `power` is recursive and fast. Look at the tree.

## Practice

--8<-- "practice-14.2.md"

## Quick check

??? question "How many calls does `fib_naive(4)` make? Check against 2·F(5) − 1."
    F(5) = 5, so 2·5 − 1 = 9 calls: f(4), f(3), f(2), f(1), f(0), f(1), f(2), f(1), f(0).

??? question "A function calls itself twice on n / 2 and does O(1) other work. How many calls in total?"
    Level k has 2ᵏ calls and there are about log₂ n levels, so about 1 + 2 + 4 + … + n < 2n calls: O(n).

<div class="done-box" data-lesson="14.2"></div>
