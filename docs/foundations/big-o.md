# 2.2 Big-O, Big-Omega and Big-Theta

*Core · about 35 minutes · builds on [2.1](counting-steps.md)*

Lesson 2.1 gave formulas like n² + n or n(n − 1)/2. Usually, exact formulas give more detail than we want. What is important is how the cost
*grows* when the input grows. When n doubles, does the work double, become four times larger, or almost not change?

Big-O notation keeps exactly that information and removes the rest. This lesson shows:

- how to simplify a formula correctly;
- what O, Ω and Θ each mean;
- how to use them to predict, before you write any code, whether a solution will be fast enough.

## Where it starts

Exact step counts are full of small details. Is `count_pairs` n(n − 1)/2 or n²/2? Is one more comparison in each pass important? To decide whether a
solution is fast enough, these details are not important. What is important is **the shape of the growth**: when the input doubles, does the work double,
become four times larger, or almost stay the same?

## The idea: keep only the part that dominates

When *n* is large, two things are true:

- The term that grows fastest becomes much larger than all the other terms.
- Constant factors (like the 3 in 3n) do not change the shape of the growth.

You can see this in the numbers:

| Exact count | n = 10 | n = 1,000,000 | Keep only |
| --- | --- | --- | --- |
| 3n + 5 | 35 | 3,000,005 | n |
| n² + n | 110 | 1,000,001,000,000 | n² |
| n(n − 1)/2 | 45 | 499,999,500,000 | n² |

So we say that these take **O(n)**, **O(n²)** and **O(n²)** time. There are two simplification rules:

1. **Drop the lower-order terms:** n² + n becomes n².
2. **Drop the constant factors:** 3n becomes n, and n²/2 becomes n².

## What O actually means

In words: "f(n) is O(g(n))" means that **from some size onwards, f(n) is at most a constant times g(n).**

The exact definition: f(n) is O(g(n)) when there are constants c > 0 and n₀ such that

\[
f(n) \le c \cdot g(n) \quad \text{for every } n \ge n_0 .
\]

Why "from some size onwards"? Small inputs are not interesting. The definition only cares about what happens when n is large.

??? question "Try it first: show that 3n + 5 is O(n)"
    Take c = 4 and n₀ = 5. For every n ≥ 5, we have 5 ≤ n, so 3n + 5 ≤ 3n + n = 4n. The definition is satisfied.

Big-O is an **upper bound**. It says "grows no faster than". So "n is O(n²)" is true, but it gives no useful information. When you state a cost, give the
tightest bound that you can justify.

### Omega and Theta

- **Ω (Omega)** is the matching lower bound. f(n) is Ω(g(n)) if, from some size onwards, f(n) ≥ c · g(n) for a constant c > 0. In words: "grows at least
  as fast as".
- **Θ (Theta)** means both bounds. f(n) is Θ(g(n)) if it is O(g(n)) and also Ω(g(n)). In words: "grows exactly like, up to constant factors".

Example: n(n − 1)/2 is Θ(n²). For n ≥ 2, it is between n²/4 and n²/2.

In interviews, people often say "O(n²)" when they mean Θ(n²). That is fine, if you know that the bound is tight.

## The common growth rates

From the slowest growth to the fastest, with approximate step counts for n = 1,000,000:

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

A plain Python loop does very approximately 10⁷ simple steps per second. The exact speed depends on the machine and on what each step does, so use this
number only as an order of magnitude.

This number gives you a useful habit: **read the limits on the input first, and then aim for a complexity that fits.**

| Largest n in the problem | Aim for at most |
| --- | --- |
| about 10 to 20 | O(2ⁿ) or O(n!) can be fine (try all options) |
| about 500 | O(n³) |
| about 5,000 | O(n²) |
| about 10⁵ to 10⁶ | O(n log n) or O(n) |
| larger, or many queries | O(log n) or O(1) per query |

LeetCode usually states limits such as `1 <= nums.length <= 10^5`. That one line tells you that an O(n²) solution will probably be too slow. You need
O(n log n) or better. (Lesson 37.2 goes further with this idea.)

## Combining costs

- **Sequence adds.** O(n) followed by O(n²) is O(n + n²) = O(n²).
- **Nesting multiplies.** An O(n) loop whose body costs O(log n) is O(n log n).
- **Different inputs keep their own letters.** A loop over a list of size n, with a loop over a list of size m inside it, is O(n · m), not O(n²).

## Space complexity

The same notation measures **extra memory**.

- The [running-minimum solution](../start/solving-unseen-problems.md) uses two variables, whatever the size of the input. That is **O(1) extra space**.
- Building a set of all the items uses **O(n)** extra space.

We usually do not count the input itself. To make that clear, we say "extra" or "auxiliary" space.

## Mistakes people make

- **Seeing two nested loops and saying O(n²) without counting** what the inner loop really does. The sixth pattern of lesson 2.1 shows a nested loop that is
  linear.
- **Writing O(2n) or O(n² + n).** Simplify them to O(n) and O(n²).
- **Forgetting hidden loops**, such as `in` on a list, slicing or `sum`. Each is O(n), so forgetting them gives a count that is too small.
- **Thinking that everything with a log in it is fast.** O(n log n) is fine. But O(n² log n) is usually too slow for n = 10⁵.
- **Using one n for two different sizes.** That hides the real cost. Keep n and m separate.

## Check yourself

??? question "Simplify 5n log n + 100n + 7."
    O(n log n). For large n, n log n grows faster than n, and the constants are dropped.

??? question "An input has up to 200,000 items. Is an O(n²) solution likely to pass?"
    No. 200,000² = 4 × 10¹⁰ steps. At about 10⁷ steps per second, that is thousands of seconds in Python. Look for O(n log n) or O(n).

<div class="done-box" data-lesson="2.2"></div>
