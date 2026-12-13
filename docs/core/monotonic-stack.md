# 10.3 Monotonic stack

*Core · about 65 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [10.1](stacks.md)*

Here is a question that comes up in many disguises: *for each item in a list, what is the first item to its right that is larger?*

- For daily temperatures: "how many days until a warmer day?"
- For stock prices: "how long until the price is higher than today's?"
- For a row of buildings: "which building blocks my view to the east?"

The obvious answer scans right from every position, which is O(n²). This lesson shows how to answer the question for every position at once, in a single O(n)
pass, with a stack whose contents are kept in sorted order.

That stack is called a *monotonic stack*, because its values only go one way from bottom to top: always decreasing, or always increasing. It takes a little time to
see why it works, so we go slowly. When you understand it, you will find it behind a whole family of problems that otherwise look hard.

## Finding the waste

Read the list from left to right. Think of each item as "waiting" until a larger item comes. When a new value x arrives, it ends the wait of *every* waiting item that
is smaller than x, all at the same moment: x is the first larger value that any of them has seen.

**Which items can be waiting at any moment?**

1. If an item was followed by a larger one, it already has its answer, and it is not waiting any more.
2. So each waiting item is at least as large as every waiting item that came after it.
3. So the waiting items, from oldest to newest, form a *decreasing* sequence. The newest waiting item is the smallest.

**That is exactly the shape that a stack can handle.** Keep the waiting items on a stack. When x arrives:

1. Look at the top, which is the smallest waiting item.
2. If it is smaller than x, its answer is x. Pop it, and look at the next one.
3. Stop when the top is not smaller than x, because everything below it is even larger.
4. Push x, which now waits too.

Try it on `[2, 1, 5, 3, 4]`:

| new item | popped (answer = new item) | stack after (values, bottom to top) |
| --- | --- | --- |
| 2 | none | 2 |
| 1 | none (1 is not larger than 2) | 2, 1 |
| 5 | 1, then 2 | 5 |
| 3 | none | 5, 3 |
| 4 | 3 | 5, 4 |

At the end, 5 and 4 are still waiting, so their answer is −1. The answers are `[5, 5, -1, 4, -1]`.

<div class="stepper" data-trace="next-greater"></div>

```python
--8<-- "dsa/u10_stacks.py:next-greater"
```

**The stack stores *positions*, not values.** That way, we know where to write each answer. In problems that ask for distances, we can subtract positions.

### Why a loop inside a loop is O(n)

The `while` loop is inside the `for` loop, which suggests O(n²). But count the pushes and pops instead:

1. Every position is pushed exactly once.
2. A position can be popped at most once.
3. So over the whole run, there are at most n pops.

So the body of the `while` runs at most n times *in total*, not n times for each item. The whole algorithm is **O(n) time and O(n) memory**. It is the same "each item is
handled at most twice" argument as in lesson 2.3.

The tests compare the function with the scan-right brute force on 2,000 random lists with repeated values.

## The kinds of monotonic-stack problems

### Choosing the direction and the comparison

Next greater, next smaller, previous greater, previous smaller: they are all the same algorithm, with one comparison changed.

| Question | Pop while the top is … | The stack stays … |
| --- | --- | --- |
| first *larger* value to the right | smaller than x (`<`) | decreasing |
| first *smaller* value to the right | larger than x (`>`) | increasing |
| "larger or equal" | `<=` instead of `<` | |

**For the *previous* larger value,** the answer for x is whatever is left on top of the stack *after* the popping, and before x is pushed. That is the nearest earlier item
that was not smaller than x.

So one pass can give you both the next boundary and the previous boundary for every item. The histogram problem below needs exactly that.

### Distances instead of values

Often the question is "how far", not "what": how many days until a warmer day, or how many days the price has been at or below today's price. The stack holds positions,
so the distance is a subtraction. Daily Temperatures below is the standard example.

### Spans: how far can this item reach?

A more powerful use asks, for each item: *how far can it extend in both directions before it meets something smaller (or larger)?*

In a histogram, a rectangle whose height is set by bar j can stretch:

- from just after the previous shorter bar,
- to just before the next shorter bar.

One pass with an increasing stack gives both boundaries for every bar. The same reasoning solves "the sum over all subarrays of their minimum", and several hard problems in
the same family.

### Circular and online versions

- **Circular:** if the list wraps around, walk it twice. The second lap answers the items that were still waiting at the end of the first lap.
- **Online:** if the items arrive one at a time and you must answer as each one arrives, the stack works too, as long as each new item only needs information about the
  past.

Next Greater Element II and Online Stock Span below show both.

## Spotting it in a problem

Look for:

- "**next greater**", "**next smaller**", "**previous greater**";
- "**how many days until**", "**how long has this been the largest**";
- any question about how far an item can **extend** before a larger or smaller one blocks it.

Histograms, buildings with views, stock spans, and "remove digits to make the smallest number" all belong here.

If the question is about the maximum of every *window*, and not the next larger item, you need the deque version in lesson 10.4.

## Worked problems

### LeetCode 739 · Daily Temperatures (Medium)

Given a list of daily `temperatures`, return a list where position i says how many days you must wait after day i for a warmer temperature. Use 0 if no warmer day comes.

This is "next greater" with distances:

1. The stack holds the days that are still waiting for a warmer day. Their temperatures decrease from bottom to top.
2. Each new day pops every waiting day that is colder. For each popped day, the answer is today minus that day.
3. Days still on the stack at the end never got a warmer day. Their answer stays at the 0 that we filled in at the start.

```python
--8<-- "dsa/worked/l10_3.py:lc739"
```

**The comparison is strict, `<`,** because "warmer" means strictly greater. A day with the same temperature does not end the wait.

**Cost.** Each day is pushed and popped at most once. So the time is O(n), and the stack uses O(n) memory.

The tests compare it with scanning forward from every day.

### LeetCode 503 · Next Greater Element II (Medium)

The same question as the lesson's first problem, but the list is circular: after the last item, the search continues from the first item. Return −1 for an item if no larger
value exists anywhere around the circle. For `[1, 2, 1]`, the answer is `[2, -1, 2]`: the last 1 wraps around and finds the 2.

**The method.** One walk through the list leaves some items waiting at the end, and their answers might be near the beginning. So walk it twice:

- **First lap:** the normal algorithm, with pushes.
- **Second lap:** only *answer* waiting items. Do not push anything new, because every item has already had its turn to wait.

After two laps, any item that is still waiting is the largest value in the list (or equal to it). Its answer really is −1.

```python
--8<-- "dsa/worked/l10_3.py:lc503"
```

`step % n` changes the step number into a position in the list. This is the wrap-around arithmetic of lesson 4.1.

**Cost.** There are 2n steps. Each position is pushed once and popped at most once. So the time is O(n), with O(n) memory.

The tests compare it with scanning around the circle from every position.

### LeetCode 901 · Online Stock Span (Medium)

Design a class `StockSpanner` with a method `next(price)`. Each call gives today's price and returns its *span*: the number of consecutive days, ending today and going back,
on which the price was at most today's price. For the prices 100, 80, 60, 70, 60, 75, 85, the spans are 1, 1, 1, 2, 1, 4, 6.

**This is "previous greater" in an online form**, where prices arrive one at a time. Today's span is the distance back to the previous day with a strictly higher price. A
monotonic stack of earlier days, with prices decreasing from bottom to top, finds that day: pop every day whose price is at most today's. The day left on top is the previous
higher one.

**A useful refinement.** Instead of storing positions and subtracting, store each day as a pair (price, span):

1. When today pops a cheaper day, that day's span already counts all the days that *it* absorbed.
2. So today's span grows by that whole amount at once.
3. The popped days will never be needed again, because today is at least as high as all of them and is more recent.

A walk through the example:

| price | popped pairs | span | stack after (price, span) |
| --- | --- | --- | --- |
| 100 | none | 1 | (100, 1) |
| 80 | none | 1 | (100, 1), (80, 1) |
| 60 | none | 1 | (100, 1), (80, 1), (60, 1) |
| 70 | (60, 1) | 1 + 1 = 2 | (100, 1), (80, 1), (70, 2) |
| 60 | none | 1 | (100, 1), (80, 1), (70, 2), (60, 1) |
| 75 | (60, 1), (70, 2) | 1 + 1 + 2 = 4 | (100, 1), (80, 1), (75, 4) |
| 85 | (75, 4), (80, 1) | 1 + 4 + 1 = 6 | (100, 1), (85, 6) |

```python
--8<-- "dsa/worked/l10_3.py:lc901"
```

**Cost.** One call can pop many days. But each day is pushed once and popped at most once over all the calls. So the cost is O(1) amortized for each call.

The tests run the example from the problem, and compare the class with one that walks back through the full price history on every call.

### LeetCode 84 · Largest Rectangle in Histogram (Hard)

Given the heights of bars of width 1, find the area of the largest rectangle that fits inside the histogram. For `[2, 1, 5, 6, 2, 3]`, the answer is 10, from the bars of
height 5 and 6.

**The idea.** Every rectangle's height is set by its shortest bar. So think of each bar j, in turn, as that shortest bar. How far can a rectangle of height `heights[j]`
stretch?

- To the left: until just after the previous bar that is shorter than it.
- To the right: until just before the next bar that is shorter.

Those are a "previous smaller" question and a "next smaller" question. An increasing monotonic stack answers both in one pass. When bar j is popped because a shorter bar
arrived at position i:

- the next smaller bar to its right is i;
- the previous smaller bar to its left is whatever is now on top of the stack. If the stack is empty, the rectangle stretches to the start.

```python
--8<-- "dsa/u10_stacks.py:histogram"
```

**The extra height 0 at the end is a *sentinel*** (a special value that makes the code simpler). It is shorter than every bar, so it forces every bar that is still on the
stack to be popped and measured. Without it, bars that never meet a shorter bar to their right would never be considered.

**The comparison `>=` also pops equal heights.** That is fine: the last bar of a run of equal bars measures the full rectangle for all of them.

**Cost.** Each bar is pushed and popped once. So the time is O(n), with O(n) memory.

The tests compare it with a brute force over every range, on 2,000 random histograms.

## Mistakes people make

1. **Storing values instead of positions.** Then you cannot write answers or calculate widths.
2. **Choosing `<` or `<=` without thinking.** That gives wrong results when values repeat. Decide on purpose whether an equal value ends a wait.
3. **Forgetting the items left on the stack at the end.** Their answers stay unset. Either fill the answer list with the "none found" value first, or add a sentinel.
4. **Thinking that the nested loop is O(n²).** That leads people to throw away a correct O(n) solution. Count the pushes and pops.

## Practice

--8<-- "practice-10.3.md"

## Check yourself

??? question "Why are the values on the next-greater stack always decreasing?"
    A value is pushed only after every smaller value on top has been popped. So whatever is below it is at least as large.

??? question "What's the total number of pops over the whole run, at most?"
    n. Every position is pushed exactly once, so it can be popped at most once.

??? question "In the circular version, why don't we push anything during the second lap?"
    Every item already waited during the first lap. The second lap only gives the items that are still waiting a chance to find a larger value near the start.

## Follow-ups interviewers ask

??? question "How do you find the previous smaller element instead of the next greater?"
    Change the comparison, and record the answer when an item is pushed, not when it is popped. After you pop everything that is larger or equal, the top of the stack is
    the previous smaller element.

??? question "Next Greater Element in a circular array?"
    Walk the array twice (indices 0 to 2n − 1, using i mod n), and push indices only on the first pass. The second pass lets elements near the end find greater ones near
    the start.

??? question "Why is Largest Rectangle in Histogram O(n)?"
    Each bar is pushed once and popped once. When a bar is popped, its widest rectangle is known: it extends to the new top on the left, and to the current index on the
    right.
<div class="done-box" data-lesson="10.3"></div>
