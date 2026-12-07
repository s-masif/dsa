# 15.2 Recurrences and the Master theorem

*Core · about 30 minutes · builds on [15.1](merge-sort.md), [3.1](../foundations/logs-and-powers.md)*

**You already know** how to read the cost of merge sort from its recursion tree.

**After this lesson you'll be able to** write a recurrence for a recursive algorithm and solve the common forms quickly,
either with the tree or with the Master theorem.

## Recurrences describe recursive cost

Let T(n) be the time on an input of size n. Merge sort makes 2 calls on n/2 and does about n work to merge:

\[
T(n) = 2\,T(n/2) + n, \qquad T(1) = 1 .
\]

Every recursive algorithm gives such an equation: count the calls, their sizes, and the work outside the calls.

| Algorithm | Recurrence | Solution |
| --- | --- | --- |
| Binary search | T(n) = T(n/2) + 1 | O(log n) |
| Fast power | T(n) = T(n/2) + 1 | O(log n) |
| Merge sort | T(n) = 2T(n/2) + n | O(n log n) |
| Visiting a balanced tree | T(n) = 2T(n/2) + 1 | O(n) |
| Sum of a list, recursively | T(n) = T(n − 1) + 1 | O(n) |
| Naive Fibonacci | T(n) = T(n − 1) + T(n − 2) + 1 | O(1.62ⁿ) |

## The Master theorem

For recurrences of the form **T(n) = a·T(n/b) + f(n)**, with a ≥ 1 calls on inputs of size n/b, compare f(n) with
n^(log_b a), the total work of all the leaves of the tree.

| Case | Condition | T(n) | Intuition |
| --- | --- | --- | --- |
| 1 | f(n) grows polynomially slower than n^(log_b a) | Θ(n^(log_b a)) | the leaves dominate |
| 2 | f(n) = Θ(n^(log_b a)) | Θ(n^(log_b a) · log n) | every level costs the same |
| 3 | f(n) grows polynomially faster, and a·f(n/b) ≤ c·f(n) for some c < 1 | Θ(f(n)) | the root dominates |

Examples:

- **Merge sort:** a = 2, b = 2, so n^(log₂ 2) = n. f(n) = n matches: case 2, Θ(n log n).
- **Binary search:** a = 1, b = 2, n^(log₂ 1) = n⁰ = 1. f(n) = 1 matches: case 2, Θ(log n).
- **Tree visit:** a = 2, b = 2, leaves n; f(n) = 1 is smaller: case 1, Θ(n).
- **T(n) = 2T(n/2) + n²:** leaves n, f(n) = n² is larger: case 3, Θ(n²).

The theorem doesn't cover recurrences like T(n − 1) + … (sizes shrinking by subtraction); use the recursion tree for
those. In interviews, drawing the tree and summing the levels is usually clearer than quoting the theorem.

## Quick check

??? question "Solve T(n) = 4T(n/2) + n."
    a = 4, b = 2, so n^(log₂ 4) = n². f(n) = n is polynomially smaller: case 1, Θ(n²).

??? question "Why is T(n) = 2T(n/2) + 1 only O(n), not O(n log n)?"
    The levels cost 1, 2, 4, … n: a doubling sum dominated by the leaves, below 2n (lesson 3.2). Merge sort is
    different because every level costs n.

<div class="done-box" data-lesson="15.2"></div>
