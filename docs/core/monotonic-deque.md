# 10.4 Monotonic deque

*Core · about 50 minutes · builds on [7.1](sliding-window-fixed.md), [7.2](sliding-window-variable.md), [10.2](queues.md), [10.3](monotonic-stack.md)*

In lesson 7.1 we found a limit. A sliding window can keep a running sum cheaply: when an item leaves, you just subtract it. But it cannot keep a running
*maximum*. When the largest item leaves the window, you do not know the next largest unless you look at everything again.

This lesson removes that limit. With a deque whose values are kept in decreasing order, you can report the maximum of every window in O(n) total, the same as
a sum.

The idea combines two things that you already know:

- the "throw away items that can never win" reasoning of the monotonic stack (lesson 10.3);
- the deque from lesson 10.2, which lets us remove items from both ends.

The first time, it seems like a trick. So we build it up from one question: which items are worth remembering?

## The problem, and the waste

Return the maximum of every block of k consecutive items. For `[1, 3, -1, -3, 5, 3, 6, 7]` with k = 3, the answer is `[3, 3, 5, 5, 6, 7]`.

Calculating `max` again for each window costs O(k) per window. So it is O(n·k) in total.

**Which items could ever be the maximum, of this window or of any later window?** Suppose an item has a *larger* item somewhere to its right inside the window:

1. That larger item is newer. So it stays in every future window for at least as long as the smaller one does.
2. And it is larger.
3. So the smaller item can never be the maximum again. We can forget it immediately.

**What is left if we forget every such item?** Only items with no larger item to their right. So the survivors, from oldest to newest, are *decreasing*. That has three
results:

- **The front is the answer.** The oldest survivor is the largest, so it is the maximum of the window.
- **New items remove from the back.** When a new item arrives, it makes every smaller survivor useless. Those are all at the newest end, so we remove them from the
  back, just like popping a monotonic stack.
- **Old items leave from the front.** When the window slides past the oldest survivor, that survivor leaves from the front.

Removing from both ends is what a deque is for.

A walk through the example (the deque shows values; in the code it holds positions):

| i | new value | removed from the back | removed from the front | deque after | window maximum |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | none | none | 1 | (window not full) |
| 1 | 3 | 1 | none | 3 | (window not full) |
| 2 | −1 | none | none | 3, −1 | 3 |
| 3 | −3 | none | none | 3, −1, −3 | 3 |
| 4 | 5 | −3, −1, 3 | none | 5 | 5 |
| 5 | 3 | none | none | 5, 3 | 5 |
| 6 | 6 | 3, 5 | none | 6 | 6 |
| 7 | 7 | 6 | none | 7 | 7 |

<div class="stepper" data-trace="window-max"></div>

```python
--8<-- "dsa/u10_stacks.py:window-max"
```

**The deque holds positions, not values.** That is for the same reason as the monotonic stack, plus one more. To know whether the front has slid out of the window, we
compare its *position* with `i − k`. Comparing values would fail as soon as two items had the same value.

### Why it's correct and why it's fast

**The invariant.** After the loop handles position i, the deque holds, in order, exactly the positions in the current window that have no larger or equal value to
their right inside the window. Their values strictly decrease from front to back, so the front is the window's maximum.

Each step keeps this true:

1. The new item removes from the back everything that it beats.
2. Then it joins at the back.
3. The front is dropped if it has left the window.

**Cost.** Every position enters the deque once and leaves at most once, from one end or the other. So, by the same counting as the monotonic stack, the total work is
**O(n)**, whatever k is. The deque never holds more than k positions, so the extra memory is **O(k)**.

The tests compare the function with `max` over every window, on 2,000 random cases.

## The kinds of monotonic-deque problems

### The maximum or minimum of every fixed window

This is the basic use. For the minimum, change the comparison so that the deque's values increase from front to back. If you need both the maximum and the minimum of
every window, run both deques together.

### Variable windows with a max or min condition

Sometimes a variable-size window (lesson 7.2) has a rule that involves its maximum or minimum. Example: "the difference between the largest and smallest value is at most
`limit`". Then keep one deque for the maximum and one for the minimum while the window grows and shrinks. When the left edge moves past the front of a deque, that front
leaves.

The worked problem 1438 below is exactly this.

### Best of the last k states

Some dynamic programming problems calculate each value from "the best of the previous k values". Done naively, that is O(k) for each step. A monotonic deque of the
previous values makes it O(1) amortized, and the whole calculation O(n).

Lesson 29.1 mentions this idea. For now, notice one thing: the "maximum of a sliding window" does not have to be a window over the input. It can be a window over anything
that you calculate along the way.

## Spotting it in a problem

These signs point to a monotonic deque:

- "**maximum** (or minimum) **of every window** of size k" (the plainest sign);
- a window problem whose rule involves the **largest or smallest value** inside the window: "max minus min at most a limit", "no item more than x above the smallest".

If you see that you wrote `max(window)` or `min(window)` inside a sliding loop, replace it with a deque.

**Also ask whether a heap would do** (lesson 19.2). A heap with lazy deletion gets O(n log n), which is often fast enough. But the deque is O(n), and usually simpler when
you know it.

## Worked problems

### LeetCode 239 · Sliding Window Maximum (Hard)

Given `nums` and `k`, return the maximum of every window of size k.

This is the lesson's problem, and the code above is the solution. It is rated Hard because the idea is not obvious, not because the code is long. So practise the
explanation. A good explanation goes like this:

1. An item with a larger, newer item in the window can never be a maximum again, so drop it.
2. So the survivors decrease from oldest to newest, and the oldest survivor is the maximum.
3. New items drop smaller survivors from the back. Survivors that slide out of the window leave from the front.
4. Every item enters and leaves the deque at most once, so the whole thing is O(n).

**Two details are worth saying out loud:**

- Answers are recorded only when the first window is complete, when `i >= k − 1`.
- Popping with `<=`, not `<`, also removes older equal values. That keeps the deque a little shorter. Popping with `<` would also give correct maximums; it only keeps
  equal values for longer.

### LeetCode 1438 · Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (Medium)

Given `nums` and `limit`, return the length of the longest subarray in which the difference between any two items is at most `limit`. For `[8, 2, 4, 7]` with limit 4,
the answer is 2.

**Step 1: restate the rule.** "Every pair differs by at most `limit`" is the same as "the largest item minus the smallest item is at most `limit`". That is because the
largest difference in any group is between its largest and smallest members.

**Step 2: check that the rule is monotonic** (in the sense of lesson 7.2). Growing a window can only raise its maximum and lower its minimum. So when a window breaks the
rule, every bigger window that contains it also breaks it. So this is a "longest valid window" problem.

**Step 3: know the maximum and minimum quickly** as the window grows and shrinks. That needs two monotonic deques:

- `highs`, with decreasing values. Its front is the maximum.
- `lows`, with increasing values. Its front is the minimum.

**The loop:**

1. A new item arrives on the right. It joins both deques, after it removes the items that it beats.
2. While the window breaks the rule, move the left edge forward.
3. Whenever a deque's front falls to the left of the window, it leaves.

```python
--8<-- "dsa/worked/l10_4.py:lc1438"
```

**Cost.** Each position enters each deque once and leaves at most once, and the left edge only moves forward. So the time is O(n), with O(n) memory for the deques in the
worst case.

A solution with a sorted container or two heaps also works, at O(n log n). It is a reasonable thing to mention if you cannot remember the deque version under pressure.

The tests compare this function with checking every subarray directly.

## Mistakes people make

1. **Comparing *values* instead of positions** to check whether the front has left the window. It fails as soon as values repeat.
2. **Recording an answer before the first window is full.** That gives extra, wrong entries at the start.
3. **Mixing up the ends.** New items and useless items are handled at the back. Expired items leave from the front.
4. **In the two-deque version, forgetting to drop the front of *both* deques** when the left edge moves. That leaves an old maximum or minimum behind.

## Practice

--8<-- "practice-10.4.md"

## Check yourself

??? question "Why can a value be thrown away as soon as a larger value arrives after it?"
    The larger value is newer, so it stays in every future window that contains the smaller one. And it is larger, so the smaller one can never be the maximum again.

??? question "Why is the deque's extra memory O(k) rather than O(n)?"
    Every position in it belongs to the current window, and the window holds k positions.

??? question "How would you get the minimum of every window instead?"
    Pop from the back while the back's value is greater than or equal to the new value. Then the values increase from front to back, and the front is the minimum.

## Follow-ups interviewers ask

??? question "Why does the deque store indices, not values?"
    To know when the front has left the window. With values only, you could not tell whether the maximum is still inside.

??? question "How would you get both the window maximum and minimum?"
    Keep two deques: one decreasing, for the maximum, and one increasing, for the minimum. That is what the absolute-difference problem in this lesson does.

??? question "Can a heap replace the deque?"
    Yes, with lazy deletion. Push (value, index) pairs, and pop the top while its index is outside the window. That is O(n log n) instead of O(n), and it is a good first
    answer.
<div class="done-box" data-lesson="10.4"></div>
