# 10.3 Monotonic stack

*Core · about 65 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [10.1](stacks.md)*

Here is a question that comes up in many disguises. For each item in a list, what's the first item to its right that's
larger? For daily temperatures, that's "how many days until a warmer day". For stock prices, it's "how long until the
price beats today's". For a row of buildings, it's "which building blocks my view to the east". The obvious answer
scans right from every position, which is O(n²). This lesson shows how to answer it for every position at once, in a
single O(n) pass, with a stack whose contents are kept in sorted order.

That stack is called a *monotonic stack*, because its values only go one way (always decreasing, or always increasing)
from bottom to top. It takes a little while to see why it works, so we'll go slowly, but once it clicks you'll find it
behind a whole family of problems that otherwise look hard.

## Finding the waste

Read the list from left to right, and think of each item as "waiting" until a larger item shows up. When a new value x
arrives, it settles the wait for *every* waiting item smaller than x at the same moment: x is the first larger value
any of them has seen.

Now, which items can be waiting at any moment? If an item has been followed by a larger one, it already has its answer
and isn't waiting any more. So among the items still waiting, each one is at least as large as every waiting item
that came after it. In other words, the waiting items, from oldest to newest, form a *decreasing* sequence, and the
newest waiting item is the smallest.

That's exactly the shape a stack can handle. Keep the waiting items on a stack. When x arrives, look at the top, which is
the smallest waiting item. If it's smaller than x, its answer is x; pop it and look at the next one. Stop when the top is
not smaller than x, because everything below it is larger still. Then push x, which now waits too.

Try it on `[2, 1, 5, 3, 4]`. The 2 waits. The 1 is not larger than 2, so it waits on top of it. The 5 arrives: it's
larger than 1, so 1's answer is 5, and larger than 2, so 2's answer is 5. Both are popped and 5 waits. The 3 waits on
top of 5. The 4 arrives: it answers the 3, but not the 5, so 3 is popped and 4 waits. At the end, 5 and 4 are still
waiting, so their answer is −1.

<div class="stepper" data-trace="next-greater"></div>

```python
--8<-- "dsa/u10_stacks.py:next-greater"
```

The stack stores *positions*, not values. That way we know where to write each answer, and in problems that ask for
distances we can subtract positions.

### Why a loop inside a loop is O(n)

The `while` loop sits inside the `for` loop, which suggests O(n²). But count the pushes and pops instead. Every position
is pushed exactly once, and it can be popped at most once. So across the whole run there are at most n pops, which means
the body of the `while` runs at most n times *in total*, not n times per item. The whole algorithm is **O(n) time and
O(n) memory**. It's the same "each item is handled at most twice" argument as in lesson 2.3. The tests compare the
function with the scan-right brute force on 2,000 random lists with repeated values.

## The kinds of monotonic-stack problems

### Choosing the direction and the comparison

Next greater, next smaller, previous greater, previous smaller: they're all the same algorithm with one comparison
changed. For the first *larger* value to the right, pop while the top is smaller than x, which keeps the stack
decreasing. For the first *smaller* value to the right, pop while the top is larger than x, which keeps it increasing.
For "larger or equal", use `<=` instead of `<`.

For the *previous* larger value, the answer for x is whatever is left on top of the stack *after* the popping and before
x is pushed, because that's the nearest earlier item that wasn't smaller than x. So one pass can give you both the next
and the previous boundary for every item, which is exactly what the histogram problem below needs.

### Distances instead of values

Often the question is "how far" rather than "what": how many days until a warmer day, how many days the price has been
at or below today's. Since the stack holds positions, the distance is a subtraction. Daily Temperatures below is the
standard example.

### Spans: how far can this item reach?

A more powerful use is to ask, for each item, how far it can extend in both directions before it meets something
smaller (or larger). In a histogram, a rectangle whose height is set by bar j can stretch from just after the previous
shorter bar to just before the next shorter bar. One pass with an increasing stack gives both boundaries for every bar.
The same reasoning solves "the sum over all subarrays of their minimum" and several hard problems in the same family.

### Circular and online versions

If the list wraps around, walk it twice; the second lap answers items that were still waiting at the end of the first.
And if the items arrive one at a time and you must answer as each arrives, the stack works online too, as long as each
new item only needs information about the past. Next Greater Element II and Online Stock Span below show both.

## Spotting it in a problem

Look for "**next greater**", "**next smaller**", "**previous greater**", "**how many days until**", "**how long has
this been the largest**", or any question about how far an item can **extend** before it's blocked by a larger or
smaller one. Histograms, buildings with views, stock spans, and "remove digits to make the smallest number" all belong
here. If the question is about the maximum of every *window* rather than the next larger item, you need the deque
version in lesson 10.4.

## Worked problems

### LeetCode 739 · Daily Temperatures (Medium)

Given a list of daily `temperatures`, return a list where position i says how many days you have to wait after day i
for a warmer temperature, or 0 if no warmer day comes.

This is next greater with distances. The stack holds the days still waiting for a warmer day, and their temperatures
decrease from bottom to top. Each new day pops every waiting day that's colder, and for each popped day the answer is
today minus that day. Days still on the stack at the end never got a warmer day, and their answer stays at the 0 we
filled in at the start.

```python
--8<-- "dsa/worked/l10_3.py:lc739"
```

The comparison is strict, `<`, because "warmer" means strictly greater; a day with the same temperature doesn't end the
wait. Each day is pushed and popped at most once, so the time is O(n) and the stack uses O(n) memory. The tests compare
it with scanning forward from every day.

### LeetCode 503 · Next Greater Element II (Medium)

Same question as the lesson's first problem, but the list is circular: after the last item, the search continues from
the first. Return −1 for an item if no larger value exists anywhere around the circle. For `[1, 2, 1]` the answer is
`[2, -1, 2]`: the last 1 wraps around and finds the 2.

Walking the list once leaves some items waiting at the end, and their answers might be near the beginning. So walk it
twice. In the second lap we only *answer* waiting items; we don't push anyone new, because every item has already had
its turn to wait. After two laps, any item still waiting is the largest value in the list (or tied with it), and its
answer really is −1.

```python
--8<-- "dsa/worked/l10_3.py:lc503"
```

`step % n` turns the step number into a position in the list, the wrap-around arithmetic of lesson 4.1. There are 2n
steps and each position is pushed once and popped at most once, so the time is O(n) with O(n) memory. The tests compare
it with scanning around the circle from every position.

### LeetCode 901 · Online Stock Span (Medium)

Design a class `StockSpanner` with a method `next(price)`. Each call gives today's price and returns its *span*: the
number of consecutive days, ending today and going back, on which the price was at most today's price. For prices
100, 80, 60, 70, 60, 75, 85 the spans are 1, 1, 1, 2, 1, 4, 6.

This is "previous greater" in an online form, where prices arrive one at a time. The span of today is the distance back
to the previous day with a strictly higher price. A monotonic stack of earlier days, with prices decreasing from bottom
to top, finds that day: pop every day whose price is at most today's, and the day left on top is the previous higher
one.

There's a nice refinement. Instead of storing positions and subtracting, store each day as a pair (price, span). When
today pops a cheaper day, that day's span already counts all the days *it* had absorbed, so today's span grows by that
whole amount at once. The popped days will never be needed again, because today is at least as high as all of them and
is more recent.

```python
--8<-- "dsa/worked/l10_3.py:lc901"
```

A single call can pop many days, but each day is pushed once and popped at most once over all the calls, so the cost is
O(1) amortized per call. The tests replay the example from the problem and compare the class with one that walks back
through the full price history on every call.

### LeetCode 84 · Largest Rectangle in Histogram (Hard)

Given the heights of bars of width 1, find the area of the largest rectangle that fits inside the histogram. For
`[2, 1, 5, 6, 2, 3]` the answer is 10, from the bars of height 5 and 6.

Every rectangle's height is set by its shortest bar. So think of each bar j in turn as that shortest bar, and ask how far
a rectangle of height `heights[j]` can stretch: left until just after the previous bar that's shorter than it, and right
until just before the next bar that's shorter. Those are a previous-smaller and a next-smaller question, and an
increasing monotonic stack answers both in one pass. When bar j is popped because a shorter bar arrived at position i,
the next smaller to its right is i, and the previous smaller to its left is whatever is now on top of the stack (or
nothing, in which case it stretches to the start).

```python
--8<-- "dsa/u10_stacks.py:histogram"
```

The extra height 0 added at the end is a *sentinel*: it's shorter than every bar, so it forces every bar still on the
stack to be popped and measured. Without it, bars that never meet a shorter bar to their right would never be
considered. The comparison `>=` pops equal heights too; that's fine, because the last of a run of equal bars measures the
full rectangle for all of them. Each bar is pushed and popped once, so the time is O(n) with O(n) memory. The tests
compare it with a brute force over every range on 2,000 random histograms.

## Mistakes people make

Storing values instead of positions makes it impossible to write answers or compute widths. Choosing `<` or `<=`
carelessly gives wrong results when values repeat, so decide deliberately whether equal values should end a wait.
Forgetting the items left on the stack at the end leaves their answers unset; either fill the answer list with the
"none found" value first, or add a sentinel. And thinking the nested loop is O(n²) leads people to discard a correct
O(n) solution. Count the pushes and pops.

## Practice

--8<-- "practice-10.3.md"

## Check yourself

??? question "Why are the values on the next-greater stack always decreasing?"
    A value is only pushed after every smaller value on top has been popped, so whatever lies below it is at least as
    large.

??? question "What's the total number of pops over the whole run, at most?"
    n. Every position is pushed exactly once, so it can be popped at most once.

??? question "In the circular version, why don't we push anything during the second lap?"
    Every item already waited during the first lap. The second lap only gives the items still waiting a chance to
    find a larger value near the start.

## Follow-ups interviewers ask

??? question "How do you find the previous smaller element instead of the next greater?"
    Flip the comparison and record the answer when an item is pushed rather than when it's popped: after popping everything that's larger or equal, the
    top of the stack is the previous smaller element.

??? question "Next Greater Element in a circular array?"
    Walk the array twice (indices 0 to 2n − 1, using i mod n), pushing indices only on the first pass. The second pass lets elements near the end find
    greater ones near the start.

??? question "Why is Largest Rectangle in Histogram O(n)?"
    Each bar is pushed once and popped once. When a bar is popped, its widest rectangle is known: it extends to the new top on the left and the current
    index on the right.
<div class="done-box" data-lesson="10.3"></div>
