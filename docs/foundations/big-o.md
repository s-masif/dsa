# 2.2 Big-O, Big-Omega and Big-Theta

*Core · about 35 minutes · builds on [2.1](counting-steps.md)*

**You already know** how to count the steps of a loop as a formula such as n² + n or n(n − 1)/2.

**After this lesson you'll be able to** simplify such formulas into O(...) form correctly, explain what O, Ω and Θ
mean, and use them to predict whether a solution is fast enough.

## The problem

Exact step counts are fussy. Is `count_pairs` n(n − 1)/2 or n²/2? Does one extra comparison per loop matter? For
deciding whether a solution is fast enough, these details don't matter. What matters is **the shape of the growth**:
does doubling the input double the work, quadruple it, or barely change it?

## The idea: keep only the part that dominates

When *n* gets large, the fastest-growing term swamps everything else, and constant factors don't change the shape.

| Exact count | n = 10 | n = 1,000,000 | Keep only |
| --- | --- | --- | --- |
| 3n + 5 | 35 | 3,000,005 | n |
| n² + n | 110 | 1,000,001,000,000 | n² |
| n(n − 1)/2 | 45 | 499,999,500,000 | n² |

So we say these take **O(n)**, **O(n²)** and **O(n²)** time. Two simplification rules:

1. **Drop lower-order terms:** n² + n becomes n².
2. **Drop constant factors:** 3n becomes n, and n²/2 becomes n².

## What O actually means

"f(n) is O(g(n))" means: **from some size onward, f(n) is at most a constant times g(n).** Formally, there are
constants c > 0 and n₀ such that

\[
f(n) \le c \cdot g(n) \quad \text{for every } n \ge n_0 .
\]

??? question "Try it first: show that 3n + 5 is O(n)"
    Take c = 4 and n₀ = 5. For every n ≥ 5 we have 5 ≤ n, so 3n + 5 ≤ 3n + n = 4n. The definition is satisfied.

Big-O is an **upper bound**. It says "grows no faster than". That makes "n is O(n²)" technically true, but useless.
When you state a cost, give the tightest bound you can justify.

### Omega and Theta

- **Ω (Omega)** is the matching lower bound: f(n) is Ω(g(n)) if, from some size on, f(n) ≥ c · g(n) for a constant
  c > 0. "Grows at least as fast as."
- **Θ (Theta)** means both: f(n) is Θ(g(n)) if it's O(g(n)) and Ω(g(n)). "Grows exactly like, up to constants."

n(n − 1)/2 is Θ(n²): for n ≥ 2 it lies between n²/4 and n²/2. In interviews people say "O(n²)" when they mean
Θ(n²); that's fine as long as you know the bound is tight.

## The common growth rates

From slowest-growing to fastest, with rough step counts for n = 1,000,000:

| Name | Notation | Steps at n = 10⁶ | Typical source |
| --- | --- | --- | --- |
| constant | O(1) | 1 | Index into a list, dict lookup |
| logarithmic | O(log n) | about 20 | Halving: binary search |
| linear | O(n) | 10⁶ | One pass over the input |
| linearithmic | O(n log n) | about 2 × 10⁷ | Sorting |
| quadratic | O(n²) | 10¹² | All pairs |
| exponential | O(2ⁿ) | astronomically large | All subsets |

```mermaid
flowchart TB
  A["O(1)"] --> B["O(log n)"] --> C["O(n)"] --> D["O(n log n)"] --> E["O(n²)"] --> F["O(2ⁿ)"]
```

## Is it fast enough?

A plain Python loop runs very roughly 10⁷ simple steps per second; the exact speed depends on the machine and on what
each step does, so treat this only as an order of magnitude. That gives a useful habit: **read the input limits first,
then aim for a complexity that fits.**

| Largest n in the problem | Aim for at most |
| --- | --- |
| about 10 to 20 | O(2ⁿ) or O(n!) can be fine (try all options) |
| about 500 | O(n³) |
| about 5,000 | O(n²) |
| about 10⁵ to 10⁶ | O(n log n) or O(n) |
| larger, or many queries | O(log n) or O(1) per query |

LeetCode usually states limits such as `1 <= nums.length <= 10^5`. That line alone tells you an O(n²) solution
will probably be too slow and you need O(n log n) or better.

## Combining costs

- **Sequence adds:** O(n) then O(n²) is O(n + n²) = O(n²).
- **Nesting multiplies:** an O(n) loop whose body is O(log n) costs O(n log n).
- **Several inputs keep their own letters:** looping over a list of size n and, inside, a list of size m is
  O(n · m), not O(n²).

## Space complexity

The same notation measures **extra memory**. The [running-minimum solution](../start/solving-unseen-problems.md) uses
two variables whatever the input size: **O(1) extra space**. Building a set of all items uses **O(n)** extra space. We
usually don't count the input itself, and we say "extra" or "auxiliary" to make that clear.

## Common mistakes

| Mistake | Correction |
| --- | --- |
| "Two loops, so O(n²)" | Count what the inner loop really does (lesson 2.1, pattern 6) |
| Writing O(2n) or O(n² + n) | Simplify: O(n), O(n²) |
| Forgetting hidden loops (`in` on a list, slicing, `sum`) | Count them as O(n) each |
| Calling everything with a log "fast" | O(n log n) is fine; O(n² log n) usually isn't for n = 10⁵ |
| Merging different sizes into one n | Keep n and m separate |

## Quick check

??? question "Simplify 5n log n + 100n + 7."
    O(n log n). For large n, n log n grows faster than n, and constants are dropped.

??? question "An input has up to 200,000 items. Is an O(n²) solution likely to pass?"
    No. 200,000² = 4 × 10¹⁰ steps, thousands of seconds in Python. Look for O(n log n) or O(n).

<div class="done-box" data-lesson="2.2"></div>
