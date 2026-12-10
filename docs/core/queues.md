# 10.2 Queues and deques

*Core · about 40 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [10.1](stacks.md)*

A stack serves the newest item first. A queue does the opposite: it serves items in the order they arrived, like a line
at a bakery. The first person to join the line is the first person served. Whenever a problem says "process these in
the order they came in", or whenever you need to explore things in the order you discovered them, you want a queue.

The idea is simple, but there's a performance trap in using a Python list for it, and the fix, `collections.deque`, is
one of the handful of library tools you'll use constantly. This lesson covers the queue, the deque (a queue that is
open at both ends), and a classic interview exercise that builds one structure out of another.

## The problem with lists

Requests arrive and must be served in arrival order. With a list, adding at the back with `append` is O(1). But
removing the front item with `pop(0)` shifts every remaining item one place to the left, which costs O(n) (lesson 4.1).
Serve n requests that way and you've spent O(n²) on shifting alone. For a few dozen items you'd never notice; for a
breadth-first search over a million cells, it's the difference between instant and minutes.

## The idea: a line with two open ends

A *queue* adds at the back and removes from the front. Python's `collections.deque`, short for "double-ended queue",
does both in O(1), and it can also add and remove at the opposite ends, front and back.

```pycon
>>> from collections import deque
>>> q = deque()
>>> q.append("a"); q.append("b"); q.append("c")
>>> q.popleft(), q.popleft()
('a', 'b')
>>> q.appendleft("z")
>>> q
deque(['z', 'c'])
```

The price of fast ends is a slow middle. Indexing `q[i]` near the middle of a deque is O(n), where for a list it's O(1).
So the rule of thumb is easy: if you work at both ends, use a deque; if you index into the middle, use a list.

## The kinds of queue problems

### Serving in arrival order

The plainest use: tasks, requests or events that must be handled first come, first served. A printer queue, a ticket
system, a simulation of customers. The code is just `append` to add and `popleft` to serve.

### Breadth-first search

The most important use, by far. Breadth-first search explores a tree or graph level by level: first everything one step
from the start, then everything two steps away, and so on. A queue makes that happen automatically, because things
discovered earlier are processed earlier. You'll use it for tree levels in lesson 17.2 and for shortest paths in
unweighted graphs in lesson 21.2.

### A moving time window

"How many events happened in the last 3,000 milliseconds?" is a queue problem when the events arrive in time order.
New events join at the back, and events that have become too old leave from the front. Because every event joins once
and leaves at most once, the total work is O(n) even though a single call might remove many old events. The worked
problem Number of Recent Calls below is this kind, and it's a close cousin of the sliding window of lesson 7.2.

### Both ends: the deque proper

Some algorithms need to add or remove at both ends. The sliding window maximum of lesson 10.4 keeps candidates in a
deque and removes them from either end. The 0-1 BFS of lesson 24.2 puts free moves at the front and costly ones at the
back. In both, the deque's O(1) ends are what make the algorithm fast.

### Building one structure from another

A favourite interview exercise asks you to build a queue using only stacks, or a stack using only queues. Nobody
does this in real code, but it's a good test of whether you understand both structures and can reason about amortized
cost. Two of the worked problems below are exactly these.

## Spotting it in a problem

The signals are "**in the order they arrive**", "**first come, first served**", "**level by level**", "**nearest
first**" or "**fewest steps**" in an unweighted grid or graph, and "**in the last t seconds**" when events come in time
order. If you also need to remove from the back, or add at the front, you need a deque rather than a plain queue.

## Worked problems

### LeetCode 933 · Number of Recent Calls (Easy)

Design a class `RecentCounter` with one method, `ping(t)`, which records a request at time `t` milliseconds and returns
how many requests happened in the last 3,000 milliseconds, from `t − 3000` to `t` inclusive. Every call uses a larger
`t` than the one before.

The promise that times only increase is what makes this a queue problem. Keep the recent times in a deque, oldest at
the front. When a new ping arrives, add its time at the back. Then remove times from the front while they're older than
`t − 3000`. They're too old for this ping, and since later pings have even larger times, they'll be too old forever, so
throwing them away loses nothing. What's left in the deque is exactly the set of recent requests.

```python
--8<-- "dsa/worked/l10_2.py:lc933"
```

A single ping can remove many old times, so its worst-case cost is O(n). But each time is added once and removed at most
once over the whole run, so n pings cost O(n) in total, which is O(1) amortized per ping. The memory is bounded by the
number of pings in any 3,000-millisecond stretch. The tests replay the example from the problem and compare the class
with one that counts all past times on every ping.

### LeetCode 232 · Implement Queue using Stacks (Easy)

Build a first-in-first-out queue with `push`, `pop`, `peek` and `empty`, using only stack operations: push to the top,
pop from the top, look at the top, check the size.

A stack reverses order: what goes in first comes out last. Two stacks reverse it twice, which restores the original
order. So keep an *inbox* stack, where every new item is pushed, and an *outbox* stack, from which items are popped.
When the outbox is empty and someone wants the front item, pour the whole inbox into the outbox, one item at a time. The
oldest item, which was at the bottom of the inbox, ends up on top of the outbox, ready to be served.

```python
--8<-- "dsa/u10_stacks.py:queue-two-stacks"
```

The important rule is to refill the outbox *only when it's empty*. Items in the outbox are older than everything in the
inbox, so pouring new items on top of them would let newer items jump the queue. A single `pop` can cost O(n) when it
triggers a refill, but each item moves from inbox to outbox at most once in its life, so n operations cost O(n) in
total: O(1) amortized, by the argument of lesson 2.3. That amortized claim is exactly what LeetCode's follow-up asks you
to achieve. The tests replay the problem's example and compare the class with a list-based queue on random operations.

### LeetCode 225 · Implement Stack using Queues (Easy)

Now the reverse: build a last-in-first-out stack with `push`, `pop`, `top` and `empty`, using only queue operations: add
at the back, remove from the front, look at the front, check the size.

This time there's no amortized trick, because a queue never reverses anything. The idea is to keep the queue arranged
so that its front is always the top of the stack. When a new item x is pushed, add it at the back, then move every older
item from the front to the back, one by one. After that rotation, x is at the front and the older items are behind it
in their previous order. Popping and peeking are then just the queue's front operations.

```python
--8<-- "dsa/worked/l10_2.py:lc225"
```

`push` costs O(n), because it rotates all the older items, while `pop`, `top` and `empty` cost O(1). The alternative is
to make `push` cheap and `pop` expensive instead, rotating everything but the last item at pop time. Which is better
depends on whether pushes or pops are more frequent, which is a nice point to raise in an interview. LeetCode's follow-up
asks for a version with one queue, which is what this is. The tests compare it with a list-based stack on random
operations.

## Mistakes people make

Using `list.pop(0)` for a large queue is the classic: it works, and it's O(n) per removal. Indexing into the middle of a
deque in a loop is the opposite trap, since `q[i]` is O(n) away from the ends. In the two-stack queue, refilling the
outbox while it still holds items breaks the order. And in time-window problems, forgetting that the window boundary is
inclusive (`t − 3000` itself counts) gives answers that are off by one at the edges.

## Practice

--8<-- "practice-10.2.md"

## Check yourself

??? question "Why must the two-stack queue refill the outbox only when it's empty?"
    Items in the outbox are older than everything in the inbox. Pouring new items on top of them would put newer items
    in front of older ones.

??? question "In Number of Recent Calls, why is it safe to throw away times older than `t − 3000`?"
    Later pings have larger times, so their windows start even later. A time too old now stays too old forever.

??? question "What's the amortized cost of each operation in the two-stack queue, and why?"
    O(1). Each item is pushed to the inbox once, moved to the outbox once and popped once, so n operations do O(n) work
    in total.

## Follow-ups interviewers ask

??? question "Why is your queue built from two stacks amortized O(1)?"
    Each item is pushed onto the input stack once, moved to the output stack once, and popped once. That's a constant amount of work per item over its
    lifetime.

??? question "What if you need a fixed-size queue that overwrites the oldest item?"
    A circular buffer: a list of size k and a head index, with positions taken modulo k. Every operation is O(1) and no memory is allocated after the
    start.

??? question "How would you make a queue safe to use from several threads?"
    Use queue.Queue in Python, which handles the locking. In an interview it's enough to say that pushes and pops must be protected by a lock or use a
    lock-free structure.
<div class="done-box" data-lesson="10.2"></div>
