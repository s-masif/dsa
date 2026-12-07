# 8.1 Prefix sums

*Core · about 30 minutes · builds on [4.1](arrays.md), [3.2](../foundations/sums.md)*

**You already know** how a sliding window reuses work between neighbouring blocks of the same size.

**After this lesson you'll be able to** answer "what's the sum of `nums[left..right]`?" for *any* range in O(1),
after O(n) preparation, and use the same idea for products and 2D grids.

## The problem

You're given `nums` and then many questions, each asking for the sum of a range `left..right`. Summing each range
directly costs up to O(n) per question; with q questions that's O(n · q). A sliding window doesn't help, because the
ranges have different lengths and come in any order.

## The idea: running totals

Store the running total **before** each position:

```text
nums    =    3   1   4   1   5   9
prefix  = 0  3   4   8   9  14  23
```

`prefix[i]` is the sum of the first i items, `nums[0:i]`. The sum of `nums[left..right]` is "everything up to
`right`" minus "everything before `left`":

\[
\text{sum}(left..right) = prefix[right + 1] - prefix[left].
\]

<div class="stepper" data-trace="prefix-build"></div>

```python
--8<-- "dsa/u08_prefix.py:prefix"
```

The extra leading 0 means "the sum of nothing". It removes special cases: the range starting at index 0 is
`prefix[right + 1] - prefix[0]`, no `if` needed.

**Time and memory:** O(n) time and O(n) space to build; then **O(1) per query**. For q queries: O(n + q).

## The same idea with products: product of everything except me

For each i, return the product of every item except `nums[i]`, **without division** (division fails when an item is
0). The product except i is (product of everything left of i) × (product of everything right of i): a prefix product
times a suffix product. Two passes fill them in, using the output array itself to save space:

```python
--8<-- "dsa/u08_prefix.py:product-except-self"
```

**Time and memory:** O(n) time, O(1) extra space besides the answer.

## Prefix sums on a grid

For rectangle sums in a 2D grid, let `P[r][c]` be the sum of the rectangle above and left of `(r, c)`. Adding the
two overlapping rectangles counts their overlap twice, so it's subtracted once (inclusion-exclusion):

```python
--8<-- "dsa/u08_prefix.py:grid-prefix"
```

Each rectangle query is then four lookups: O(1).

## Common mistakes

| Mistake | Fix |
| --- | --- |
| Building `prefix` with n entries instead of n + 1 | Keep the leading 0; it makes the formula uniform |
| Using `prefix[right] - prefix[left]` | That excludes `nums[right]`; use `right + 1` |
| Recomputing prefix sums inside a loop of queries | Build once, outside |
| Forgetting that prefix sums need the array not to change | If values change between queries, see Fenwick trees (lesson 32.1) |

## When to reach for it

- **Many range-sum queries** on an array that doesn't change.
- "Sum / count / product of everything **left of i** and **right of i**".
- Comparing parts of an array that start at the beginning: "**balance point**", "**pivot index**".
- A building block for subarray-sum counting (next lesson).

## Practice

--8<-- "practice-8.1.md"

## Quick check

??? question "Using `prefix` for nums = [2, -1, 3, 5], what's the sum of indices 1..3?"
    prefix = [0, 2, 1, 4, 9]. Sum = prefix[4] − prefix[1] = 9 − 2 = 7, which is −1 + 3 + 5.

??? question "Why does Product of Array Except Self avoid division?"
    If one item is 0, dividing the total product by it's undefined, and the total is 0 anyway. Prefix and suffix
    products handle zeros with no special case.

<div class="done-box" data-lesson="8.1"></div>
