# 3.1 Logarithms and powers of two

*Core · about 20 minutes · builds on [2.2](big-o.md)*

Logarithms have a reputation for being difficult, but in algorithms they mean one simple thing: how many times you can halve a number
before it reaches 1. That count turns up whenever an algorithm throws away half of what's left, which is why binary search, balanced trees and
heaps are so fast. This lesson explains what a logarithm counts, how to estimate one in your head, and which code shapes produce O(log n).

## The idea: a logarithm counts halvings

**log₂ n is the number of times you can halve n before reaching 1.** Put another way, it's the power you must raise 2
to to get n:

\[
2^k = n \quad\Longleftrightarrow\quad k = \log_2 n .
\]

| n | 1 | 2 | 4 | 8 | 1,024 | about 10⁶ | about 10⁹ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| log₂ n | 0 | 1 | 2 | 3 | 10 | about 20 | about 30 |

Memorise one fact: **2¹⁰ = 1,024 ≈ 1,000.** So every factor of 1,000 adds about 10 to log₂ n. A million is about
2²⁰; a billion is about 2³⁰.

```pycon
>>> 2 ** 10, 2 ** 20
(1024, 1048576)
>>> import math
>>> math.log2(1_000_000)
19.931568569324174
>>> (1_000_000).bit_length()     # number of binary digits = floor(log2 n) + 1
20
```

## Why the base doesn't matter in O(...)

log₃ n, log₂ n and log₁₀ n differ only by a constant factor (for example, log₂ n = log₁₀ n / log₁₀ 2, about
3.32 × log₁₀ n). Constant factors disappear in O-notation, so we just write **O(log n)**.

## Code shapes that give O(log n)

- A value is **divided by a constant** each step: `while n > 0: n //= 2`.
- A **range is cut in half** each step: binary search (lesson 12.1).
- A value is **multiplied by a constant** until it passes n: `size *= 2` (lesson 2.1, pattern 6).
- Walking **from a leaf to the root** of a balanced tree, whose height is about log₂ n (lessons 18 and 19).

## Powers of two you'll meet

| Expression | Meaning | Where |
| --- | --- | --- |
| 2ⁿ | Number of subsets of n items | Backtracking (lesson 16.1) |
| 2^(h+1) − 1 | Most nodes in a binary tree of height h | Trees (lesson 17.1) |
| 1 + 2 + 4 + … + 2ᵏ = 2^(k+1) − 1 | Doubling sums | Lesson 3.2 |

## Check yourself

??? question "Roughly how many steps does binary search need on a sorted list of 4 billion items?"
    About 32, because 4 billion ≈ 2³². Each step halves the range.

??? question "Is O(log n²) different from O(log n)?"
    No: log(n²) = 2 log n, and the constant 2 is dropped.

<div class="done-box" data-lesson="3.1"></div>
