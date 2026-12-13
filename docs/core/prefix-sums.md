# 8.1 Prefix sums

*Core · about 55 minutes · builds on [3.2](../foundations/sums.md), [7.1](sliding-window-fixed.md)*

Imagine that you keep a notebook of your daily spending. From time to time, someone asks how much you spent between two dates.

- You could add up the days between the two dates each time someone asks.
- But if people ask often, a better habit is to write a *running total* next to each day. Then the spending between two dates is the difference of two
  running totals: the total at the end date, minus the total just before the start date. That is one subtraction, however long the period is.

That running total is a *prefix sum*. It is one of the simplest and most useful ideas in this handbook:

- It answers "what is the sum of this range?" in O(1), after one O(n) pass of preparation.
- It also appears, in disguise, in many problems that do not mention ranges at all.
- In the next two lessons, it becomes the base of two more techniques.

## The idea, on paper

Write the list. Under it, write the running total *before* each position, starting from 0:

```text
nums    =    3   1   4   1   5   9
prefix  = 0  3   4   8   9  14  23
```

So `prefix[i]` is the sum of the first i items, `nums[0:i]`. The list `prefix` has one more entry than `nums`.

Now the sum of `nums[left..right]`, with both ends included, is "everything up to and including `right`" minus "everything before `left`":

\[
\text{sum}(left..right) = prefix[right + 1] - prefix[left].
\]

For example, the sum of positions 2 to 4 is 4 + 1 + 5 = 10. With the formula: `prefix[5] − prefix[2] = 14 − 4 = 10`.

<div class="stepper" data-trace="prefix-build"></div>

```python
--8<-- "dsa/u08_prefix.py:prefix"
```

**Why the leading 0 is important.** People are tempted to leave it out. It stands for "the sum of nothing", and it removes a special case. A range that starts at
position 0 is simply `prefix[right + 1] − prefix[0]`, with no `if`. Without the 0, you would write the formula one way for ranges that start at 0 and another way for
the rest. That is where off-by-one bugs live.

**Cost.**

- Building the list takes O(n) time and O(n) memory.
- After that, every range sum is O(1).
- For q questions, the total is O(n + q). Adding up each range directly would cost O(n·q).

**A limit.** This only works while the list does not change. If values change between questions, each change forces you to build the prefix sums again. Lesson 32.1
shows structures (Fenwick trees and segment trees) that handle changes in O(log n).

## The kinds of prefix-sum problems

### Many range questions

This is the direct use: a list that does not change, and many questions about range sums, range averages or range counts.

Count questions work too, because a count is a sum of 1s and 0s. Example: "how many even numbers are in positions 3 to 9?" Build prefix sums over a list that has a 1
wherever the number is even, and a 0 elsewhere.

### Everything to my left, everything to my right

Many problems compare, for each position, what is on its left with what is on its right.

- A prefix sum gives the left part in O(1).
- The total, minus the left part, minus the item itself, gives the right part.

Often you do not even need the whole prefix list, only a running total as you walk. Find Pivot Index below is the example. The same idea works with products instead of
sums. That is the worked problem Product of Array Except Self.

### Prefix sums on a grid

For a 2D grid, let `P[r][c]` be the sum of the rectangle that covers rows 0 to r − 1 and columns 0 to c − 1. Again, there is an extra row and an extra column of zeros
at the start.

Building it uses *inclusion and exclusion*. The rectangle up to `(r, c)` is:

- the cell itself,
- plus the rectangle above it,
- plus the rectangle to its left,
- minus their overlap, because the overlap was counted twice.

```python
--8<-- "dsa/u08_prefix.py:grid-prefix"
```

A query for any rectangle uses the same reasoning in reverse:

- the big rectangle from the top-left corner of the grid down to the rectangle's bottom-right corner,
- minus the strip above the rectangle,
- minus the strip to its left,
- plus the corner piece, which was subtracted twice.

That is four lookups, O(1). Draw it once with four overlapping rectangles, and you will never need to memorise it.

### Prefix sums plus a hash map

The most powerful use of prefix sums is counting subarrays with a given sum, even when the numbers can be negative. The sliding window cannot do that.

The idea: a subarray sum is a difference of two prefix sums. So "is there a subarray that ends here and sums to k?" becomes "have I seen the prefix sum `current − k`
before?". That is a hash map question. It is the whole of lesson 8.2.

### The reverse direction: difference arrays

Prefix sums change a list into running totals. The opposite operation changes running totals back into a list of differences. It makes "add 5 to every position from 10 to
1,000" an O(1) operation. That is lesson 8.3.

## Spotting it in a problem

These signs point to prefix sums:

- **many range-sum questions on a list that does not change** (the plainest sign);
- words like "sum of everything **to the left of i** and **to the right of i**", "**balance point**", "**pivot index**", "**equilibrium**", and "**product of all other
  elements**";
- in 2D, any problem with many rectangle sums;
- a problem about *subarrays with a given sum*, where the numbers can be negative. Think of prefix sums with a hash map before anything else.

## Worked problems

### LeetCode 724 · Find Pivot Index (Easy)

Given a list `nums`, return the leftmost position where the sum of everything to its left equals the sum of everything to its right. Return −1 if there is no such
position. The sums do not include the item itself, and an empty side counts as 0. For `[1, 7, 3, 6, 5, 6]`, the answer is 3: the left side is 1 + 7 + 3 = 11, and the right
side is 5 + 6 = 11.

**The slow way** calculates both sums again for every position, which is O(n²).

**The better way.** If we know the total sum, we only need the left sum, because:

> right sum = total − left sum − the item itself

And the left sum is just a running total as we walk. So:

1. Calculate the total once.
2. Walk from left to right, and keep the running total of everything before the current position.
3. At each position, compare the left sum with the right sum.

```python
--8<-- "dsa/worked/l08_1.py:lc724"
```

**Cost.** Two passes (one is hidden inside `sum`), O(n) time, and O(1) extra memory.

This is prefix sums without the prefix list. We never need an old prefix value again, only the current one, so a single variable is enough. That simplification is common
when you understand what the list was for.

### LeetCode 238 · Product of Array Except Self (Medium)

Given a list `nums`, return a list where position i holds the product of every number except `nums[i]`. You may not use division, and the solution must run in O(n). For
`[1, 2, 3, 4]`, the answer is `[24, 12, 8, 6]`.

**Why the problem forbids division.** The obvious trick is to multiply everything and then divide by each item in turn. It fails as soon as an item is 0.

**The left-right idea.** The product of everything except position i is:

> (product of everything left of i) × (product of everything right of i)

Those are a *prefix product* and a *suffix product*.

**The neat version** fills them in two passes, and uses the answer list itself as storage:

1. The first pass goes from left to right. It stores in `answer[i]` the product of everything before i.
2. The second pass goes from right to left, with a running product of everything after i, and multiplies it in.

```python
--8<-- "dsa/u08_prefix.py:product-except-self"
```

A walk through `[1, 2, 3, 4]`:

| i | product before i (first pass) | product after i (second pass) | answer[i] |
| --- | --- | --- | --- |
| 0 | 1 | 2 × 3 × 4 = 24 | 24 |
| 1 | 1 | 3 × 4 = 12 | 12 |
| 2 | 1 × 2 = 2 | 4 | 8 |
| 3 | 1 × 2 × 3 = 6 | 1 | 6 |

**Cost.** Two passes, O(n) time, and O(1) extra memory besides the answer list, which the problem says does not count.

**Zeros need no special handling.** A 0 makes every product that includes it 0, which is correct.

The tests compare this with multiplying everything except i directly, on random lists that include zeros and negative numbers.

### LeetCode 304 · Range Sum Query 2D – Immutable (Medium)

This is a *design* problem. You write a class `NumMatrix` that receives a grid of numbers once. Then it answers many calls to `sumRegion(row1, col1, row2, col2)`. Each call
asks for the sum of the rectangle with those corners. LeetCode calls `sumRegion` up to 10⁴ times.

**How to think about design problems.** They are graded on the total cost of a series of calls. So the question is always: how do we divide the work between the
preparation and each call?

- If the constructor does nothing, each call costs O(rows × columns).
- If the constructor builds the 2D prefix sums, that costs O(rows × columns) once, and every call is O(1).

With many calls, the second choice is clearly better.

```python
--8<-- "dsa/worked/l08_1.py:lc304"
```

The class is short because the work is in the two functions shown earlier. (In our code, the method is called `sum_region`, in Python style. LeetCode's template calls it
`sumRegion`.)

**Cost.** The constructor is O(rows × columns) in time and memory. Each query is O(1).

The tests run the example from the problem statement. Then they compare the class with a version that adds up every rectangle directly, over random grids and random
queries.

## Mistakes people make

1. **Giving `prefix` n entries instead of n + 1.** This is the most common mistake. It forces special cases and causes off-by-one bugs.
2. **Writing `prefix[right] − prefix[left]`.** This leaves out `nums[right]`.
3. **Building the prefix list inside the loop that answers questions**, instead of once before it. That throws away the whole benefit.
4. **In 2D, forgetting to add back the corner that was subtracted twice.** The answers are then wrong by exactly that corner.
5. **Using prefix sums when the list changes between questions.** Each change forces a full rebuild.

## Practice

--8<-- "practice-8.1.md"

## Check yourself

??? question "Using `prefix` for nums = [2, -1, 3, 5], what's the sum of positions 1..3?"
    prefix = [0, 2, 1, 4, 9]. The sum is prefix[4] − prefix[1] = 9 − 2 = 7, which is −1 + 3 + 5.

??? question "Why does Product of Array Except Self avoid division?"
    If an item is 0, you cannot divide the total product by it, and the total is 0 anyway. Prefix and suffix products handle zeros with no special case.

??? question "How would you count the vowels in many ranges of a fixed string?"
    Build prefix sums over a list with 1 for each vowel and 0 for every other character. The vowel count of any range is then one subtraction.

## Follow-ups interviewers ask

??? question "Product of Array Except Self without the extra arrays?"
    Write the prefix products into the answer list. Then sweep from the right with one running suffix product, and multiply it in. That is O(1) extra memory besides
    the output.

??? question "What if the array changes between range-sum queries?"
    Prefix sums need an O(n) rebuild after every change. Use a Fenwick tree or a segment tree (lesson 32.1): O(log n) for each update and each query.

??? question "How do you get a 2D range sum in O(1)?"
    Calculate P[r][c] = the sum of the rectangle from (0, 0) to (r − 1, c − 1) in advance. Then the rectangle that covers rows r1 to r2 − 1 and columns c1 to c2 − 1
    has the sum P[r2][c2] − P[r1][c2] − P[r2][c1] + P[r1][c1], by inclusion and exclusion. (For LeetCode's inclusive corners, use r2 + 1 and c2 + 1.)
<div class="done-box" data-lesson="8.1"></div>
