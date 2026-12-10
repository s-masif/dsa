# 10.4 Monotonic deque

*Core · about 50 minutes · builds on [7.1](sliding-window-fixed.md), [7.2](sliding-window-variable.md), [10.2](queues.md), [10.3](monotonic-stack.md)*

In lesson 7.1 we ran into a wall. A sliding window can keep a running sum cheaply, because when an item leaves you just
subtract it. But it can't keep a running *maximum*, because when the largest item leaves the window, you have no idea
what the next largest is without looking at everything again. This lesson knocks that wall down. With a deque whose
values are kept in decreasing order, you can report the maximum of every window in O(n) total, the same as a sum.

The idea combines two things you already know: the "throw away items that can never win" reasoning of the monotonic
stack (lesson 10.3), and the deque from lesson 10.2, which lets us remove items from both ends. It's one of those
techniques that feels like a trick the first time, so we'll build it up from the question of which items are worth
remembering.

## The problem, and the waste

Return the maximum of every block of k consecutive items. For `[1, 3, -1, -3, 5, 3, 6, 7]` with k = 3 the answer is
`[3, 3, 5, 5, 6, 7]`. Recomputing `max` for each window costs O(k) per window, so O(n·k) in total.

Think about which items in a window could ever be the maximum, of this window or of any later one. Suppose an item has a
*larger* item somewhere to its right inside the window. That larger item is newer, so it will stay in every future
window at least as long as the smaller one does. And it's larger. So the smaller item can never be the maximum again,
and we can forget it immediately.

If we forget every such item, what's left? Items with no larger item to their right, which means the survivors, from
oldest to newest, are *decreasing*. The oldest survivor is the largest, so it's the maximum of the window. When a new
item arrives, it makes every smaller survivor useless, and those are all at the newest end, so we remove them from the
back, just like popping a monotonic stack. And when the window slides past the oldest survivor, it leaves from the front.
Removing from both ends is what a deque is for.

<div class="stepper" data-trace="window-max"></div>

```python
--8<-- "dsa/u10_stacks.py:window-max"
```

The deque holds positions, not values, for the same reason as the monotonic stack, plus one more: to know whether the
front has slid out of the window, we compare its *position* with `i − k`. Comparing values would fail as soon as two
items had the same value.

### Why it's correct and why it's fast

After handling position i, the deque holds, in order, exactly the positions in the current window that have no larger
or equal value to their right inside the window. Their values strictly decrease from front to back, so the front is the
window's maximum. Each step keeps this true: the new item removes from the back everything it beats, then joins at the
back, and the front is dropped if it has left the window.

Every position enters the deque once and leaves at most once, from one end or the other. So, by the same counting as the
monotonic stack, the total work is **O(n)**, whatever k is. The deque never holds more than k positions, so the extra
memory is **O(k)**. The tests compare the function with `max` over every window on 2,000 random cases.

## The kinds of monotonic-deque problems

### The maximum or minimum of every fixed window

This is the basic use. For the minimum, flip the comparison so that the deque's values increase from front to back. You
can run both at once if you need the maximum and the minimum of every window.

### Variable windows with a max or min condition

When a variable-size window (lesson 7.2) has a rule that involves its maximum or minimum, such as "the difference
between the largest and smallest value is at most `limit`", you keep one deque for the maximum and one for the minimum
while the window grows and shrinks. When the left edge moves past the front of a deque, that front leaves. The worked
problem 1438 below is exactly this.

### Best of the last k states

Some dynamic programming problems compute each value from "the best of the previous k values". Done naively, that's
O(k) per step. A monotonic deque of the previous values makes it O(1) amortized, and the whole computation O(n). You'll
see this idea mentioned in lesson 29.1; for now, just notice that "maximum of a sliding window" doesn't have to be a
window over the input, it can be a window over anything you compute along the way.

## Spotting it in a problem

The plainest signal is "**maximum** (or minimum) **of every window** of size k". The other is a window problem whose rule
involves the **largest or smallest value** inside the window: "max minus min at most a limit", "no item more than x above
the smallest". If you find yourself writing `max(window)` or `min(window)` inside a sliding loop, that's the cue to
replace it with a deque. Ask also whether a heap (lesson 19.2) would do: a heap with lazy deletion gets O(n log n), which
is often fast enough, but the deque is O(n) and usually simpler once you know it.

## Worked problems

### LeetCode 239 · Sliding Window Maximum (Hard)

Given `nums` and `k`, return the maximum of every window of size k. This is the lesson's problem, and the code above is
the solution. It's rated Hard because the idea is not obvious, not because the code is long, so the thing to practise is
the explanation. A good one goes like this. An item with a larger, newer item in the window can never be a maximum
again, so drop it. The survivors decrease from oldest to newest, so the oldest survivor is the maximum. New items drop
smaller survivors from the back, and survivors that slide out of the window leave from the front. Every item enters and
leaves the deque at most once, so the whole thing is O(n).

Two details are worth saying out loud. Answers are only recorded once the first window is complete, when `i >= k − 1`.
And popping with `<=` rather than `<` removes equal older values too, which keeps the deque a little shorter; popping
with `<` would also give correct maximums, it just keeps equal values around longer.

### LeetCode 1438 · Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (Medium)

Given `nums` and `limit`, return the length of the longest subarray in which the difference between any two items is at
most `limit`. For `[8, 2, 4, 7]` with limit 4 the answer is 2.

First, restate the rule. "Every pair differs by at most `limit`" is the same as "the largest item minus the smallest item
is at most `limit`", because the largest difference in any group is between its largest and smallest members. That rule is
monotonic in the sense of lesson 7.2: growing a window can only raise its maximum and lower its minimum, so once a window
breaks the rule, every bigger window that contains it breaks it too. So this is a "longest valid window" problem.

The only question is how to know the window's maximum and minimum quickly as it grows and shrinks. That's two monotonic
deques: `highs`, with decreasing values, whose front is the maximum, and `lows`, with increasing values, whose front is
the minimum. When a new item arrives on the right, it joins both deques after removing the items it beats. While the
window breaks the rule, we move the left edge forward, and whenever a deque's front falls to the left of the window, it
leaves.

```python
--8<-- "dsa/worked/l10_4.py:lc1438"
```

Each position enters each deque once and leaves at most once, and the left edge only moves forward, so the time is O(n),
with O(n) memory for the deques in the worst case. A solution with a sorted container or two heaps works too, at
O(n log n), and is a reasonable thing to mention if you can't remember the deque version under pressure. The tests compare
this function with checking every subarray directly.

## Mistakes people make

Checking whether the front has left the window by comparing *values* instead of positions fails as soon as values
repeat. Recording an answer before the first window is full gives extra, wrong entries at the start. Mixing up the ends
is easy: new items and useless items are handled at the back, while expired items leave from the front. And in the
two-deque version, forgetting to drop the front of *both* deques when the left edge moves leaves a stale maximum or
minimum behind.

## Practice

--8<-- "practice-10.4.md"

## Check yourself

??? question "Why can a value be thrown away as soon as a larger value arrives after it?"
    The larger value is newer, so it stays in every future window that contains the smaller one, and it's larger, so
    the smaller one can never be the maximum again.

??? question "Why is the deque's extra memory O(k) rather than O(n)?"
    Every position in it belongs to the current window, which holds k positions.

??? question "How would you get the minimum of every window instead?"
    Pop from the back while the back's value is greater than or equal to the new value, so the values increase from
    front to back and the front is the minimum.

## Follow-ups interviewers ask

??? question "Why does the deque store indices, not values?"
    To know when the front has left the window. With values alone, you couldn't tell whether the maximum is still inside.

??? question "How would you get both the window maximum and minimum?"
    Keep two deques, one decreasing for the maximum and one increasing for the minimum. That's what the absolute-difference problem in this lesson does.

??? question "Can a heap replace the deque?"
    Yes, with lazy deletion: push (value, index) pairs and pop the top while its index is outside the window. That's O(n log n) instead of O(n), and it's
    a fine first answer.
<div class="done-box" data-lesson="10.4"></div>
