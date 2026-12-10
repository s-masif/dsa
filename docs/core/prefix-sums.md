# 8.1 Prefix sums

*Core · about 55 minutes · builds on [3.2](../foundations/sums.md), [7.1](sliding-window-fixed.md)*

Imagine keeping a notebook of your daily spending, and every so often someone asks you how much you spent between
two dates. You could add up the days in between each time you're asked. But if you're asked often, a better habit is
to write a running total next to each day. Then the spending between two dates is just the difference of two running
totals: the total at the end date minus the total just before the start date. One subtraction, however long the
period.

That running total is a *prefix sum*, and it's one of the simplest and most useful ideas in this handbook. It lets you
answer "what's the sum of this range?" in O(1), after one O(n) pass of preparation. It also shows up in disguise in
many problems that don't mention ranges at all, and in the next two lessons it becomes the basis of two more
techniques.

## The idea, on paper

Write the list and, under it, the running total *before* each position, starting from 0:

```text
nums    =    3   1   4   1   5   9
prefix  = 0  3   4   8   9  14  23
```

So `prefix[i]` is the sum of the first i items, `nums[0:i]`, and the list `prefix` has one more entry than `nums`.
Now the sum of `nums[left..right]`, both ends included, is "everything up to and including `right`" minus "everything
before `left`":

\[
\text{sum}(left..right) = prefix[right + 1] - prefix[left].
\]

For example, the sum of positions 2 to 4 (that's 4 + 1 + 5 = 10) is `prefix[5] − prefix[2] = 14 − 4 = 10`.

<div class="stepper" data-trace="prefix-build"></div>

```python
--8<-- "dsa/u08_prefix.py:prefix"
```

The leading 0 deserves a word, because it's the part people are tempted to leave out. It stands for "the sum of
nothing", and it removes a special case: a range that starts at position 0 is `prefix[right + 1] − prefix[0]`, with
no `if` needed. Without the 0, you'd write the formula one way for ranges starting at 0 and another way for the rest,
and that's where off-by-one bugs live.

Building the list takes O(n) time and O(n) memory. After that every range sum is O(1). For q questions the total is
O(n + q), against O(n·q) for adding up each range directly. Note that this only works while the list doesn't change.
If values are updated between questions, each update would force you to rebuild the prefix sums; lesson 32.1 shows
structures (Fenwick trees and segment trees) that handle updates in O(log n).

## The kinds of prefix-sum problems

### Many range questions

This is the direct use: an unchanging list and many questions about range sums, range averages or range counts. Count
questions work too, because a count is a sum of 1s and 0s. To answer "how many even numbers are in positions 3 to 9?",
build prefix sums over a list that has a 1 wherever the number is even.

### Everything to my left, everything to my right

Many problems compare, for each position, what lies to its left with what lies to its right. A prefix sum tells you the
left part in O(1), and the total minus the left part minus the item itself gives the right part. Often you don't even
need the whole prefix list, just a running total as you walk. Find Pivot Index below is the example. The same idea works
with products instead of sums, which is the worked problem Product of Array Except Self.

### Prefix sums on a grid

For a 2D grid, let `P[r][c]` be the sum of the rectangle that covers rows 0 to r − 1 and columns 0 to c − 1, again
with an extra row and column of zeros at the start. Building it uses *inclusion and exclusion*: the rectangle up to
`(r, c)` is the cell itself, plus the rectangle above it, plus the rectangle to its left, minus their overlap, which was
counted twice.

```python
--8<-- "dsa/u08_prefix.py:grid-prefix"
```

A query for any rectangle then uses the same reasoning in reverse: the big rectangle down to the bottom-right corner,
minus the strip above, minus the strip to the left, plus the corner that was subtracted twice. Four lookups, O(1).
Draw it once with four overlapping rectangles and you'll never need to memorise it.

### Prefix sums plus a hash map

The most powerful use of prefix sums is counting subarrays with a given sum, even when the numbers can be negative,
which is something the sliding window can't do. The idea is that a subarray sum is a difference of two prefix sums, so
"is there a subarray summing to k ending here?" becomes "have I seen the prefix sum `current − k` before?", a hash map
question. That's the whole of lesson 8.2.

### The reverse direction: difference arrays

Prefix sums turn a list into running totals. The opposite operation turns running totals back into a list of
differences, and it makes "add 5 to every position from 10 to 1,000" an O(1) operation. That's lesson 8.3.

## Spotting it in a problem

The plainest signal is **many range-sum questions on a list that doesn't change**. Others are phrases like "sum of
everything **to the left of i** and **to the right of i**", "**balance point**", "**pivot index**", "**equilibrium**",
and "**product of all other elements**". In 2D, any problem with many rectangle sums. And whenever a problem is about
*subarrays with a given sum* and the numbers can be negative, think prefix sums with a hash map before anything else.

## Worked problems

### LeetCode 724 · Find Pivot Index (Easy)

Given a list `nums`, return the leftmost position where the sum of everything to its left equals the sum of
everything to its right, or −1 if there is none. The sums don't include the item itself, and an empty side counts as 0.
For `[1, 7, 3, 6, 5, 6]` the answer is 3: the left side is 1 + 7 + 3 = 11 and the right side is 5 + 6 = 11.

The slow way recomputes both sums for every position, which is O(n²). With the total sum known, we only need the left
sum, because the right sum is "total minus left minus the item itself". And the left sum is just a running total as we
walk. So: compute the total once, then walk left to right, keeping the running total of everything before the current
position.

```python
--8<-- "dsa/worked/l08_1.py:lc724"
```

Two passes (one hidden inside `sum`), O(n) time, O(1) extra memory. This is prefix sums without the prefix list. We
never need an old prefix value again, only the current one, so a single variable is enough. That's a common
simplification once you understand what the list was for.

### LeetCode 238 · Product of Array Except Self (Medium)

Given a list `nums`, return a list where position i holds the product of every number except `nums[i]`. You may not
use division, and the solution should run in O(n). For `[1, 2, 3, 4]` the answer is `[24, 12, 8, 6]`.

Why forbid division? Because the obvious trick, multiplying everything and dividing by each item in turn, breaks as
soon as an item is 0. The problem is pushing you towards the left-right idea. The product of everything except i is
the product of everything *left* of i, times the product of everything *right* of i. Those are a prefix product and a
suffix product.

The neat version fills them in two passes and uses the answer list itself as storage. The first pass goes left to
right and stores in `answer[i]` the product of everything before i. The second pass goes right to left with a running
product of everything after i, and multiplies it in.

```python
--8<-- "dsa/u08_prefix.py:product-except-self"
```

Two passes, O(n) time, and O(1) extra memory besides the answer list, which the problem says doesn't count. Zeros need
no special handling: a 0 simply makes every product that includes it 0, which is correct. The tests compare this with
multiplying everything except i directly, on random lists that include zeros and negative numbers.

### LeetCode 304 · Range Sum Query 2D – Immutable (Medium)

This is a *design* problem. You write a class `NumMatrix` that receives a grid of numbers once, and then answers many
calls to `sumRegion(row1, col1, row2, col2)`, each asking for the sum of the rectangle with those corners. LeetCode
will call `sumRegion` up to 10⁴ times.

Design problems are graded on the total cost of a sequence of calls, so the question is always how to split the work
between preparation and each call. Doing nothing in the constructor makes each call O(rows × columns). Building the
2D prefix sums in the constructor costs O(rows × columns) once and makes every call O(1). With many calls, the second
is clearly better.

```python
--8<-- "dsa/worked/l08_1.py:lc304"
```

The class is short because the work is in the two functions shown earlier. (In our code the method is spelled
`sum_region`, in Python style; LeetCode's template calls it `sumRegion`.) The constructor is O(rows × columns) time and
memory, and each query is O(1). The tests replay the example from the problem statement, then compare the class with a
version that adds up every rectangle directly, over random grids and random queries.

## Mistakes people make

The most common is giving `prefix` n entries instead of n + 1, which forces special cases and invites off-by-one bugs.
The next is writing `prefix[right] − prefix[left]`, which leaves out `nums[right]`. Building the prefix list inside the
loop that answers questions, instead of once before it, throws away the whole benefit. In 2D, forgetting to add back
the corner that was subtracted twice gives answers that are wrong by exactly that corner. And using prefix sums when the
list changes between questions forces a rebuild after every update.

## Practice

--8<-- "practice-8.1.md"

## Check yourself

??? question "Using `prefix` for nums = [2, -1, 3, 5], what's the sum of positions 1..3?"
    prefix = [0, 2, 1, 4, 9]. The sum is prefix[4] − prefix[1] = 9 − 2 = 7, which is −1 + 3 + 5.

??? question "Why does Product of Array Except Self avoid division?"
    If an item is 0, dividing the total product by it is impossible, and the total is 0 anyway. Prefix and suffix
    products handle zeros with no special case.

??? question "How would you count the vowels in many ranges of a fixed string?"
    Build prefix sums over a list with 1 for each vowel and 0 otherwise. The vowel count of any range is then one
    subtraction.

## Follow-ups interviewers ask

??? question "Product of Array Except Self without the extra arrays?"
    Write the prefix products into the answer list, then sweep from the right with a single running suffix product, multiplying it in. That's O(1) extra
    memory besides the output.

??? question "What if the array changes between range-sum queries?"
    Prefix sums need an O(n) rebuild after every change. Use a Fenwick tree or segment tree (lesson 32.1): O(log n) per update and per query.

??? question "How do you get a 2D range sum in O(1)?"
    Precompute P[r][c] = sum of the rectangle from (0, 0) to (r − 1, c − 1). Any rectangle's sum is P[r2][c2] − P[r1][c2] − P[r2][c1] + P[r1][c1], by
    inclusion and exclusion.
<div class="done-box" data-lesson="8.1"></div>
