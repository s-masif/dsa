# 10.2 Queues and deques

*Core · about 40 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [10.1](stacks.md)*

A stack serves the newest item first. A *queue* does the opposite: it serves items in the order in which they arrived, like a line of people at a bakery.
The first person who joins the line is the first person who is served.

You want a queue in two situations:

- a problem says "process these in the order in which they came in";
- you need to explore things in the order in which you discovered them.

The idea is simple. But a Python list is a performance trap for it. The fix, `collections.deque`, is one of the small number of library tools that you will
use all the time. This lesson covers:

- the queue;
- the *deque*, a queue that is open at both ends;
- a classic interview exercise that builds one structure out of another.

## The problem with lists

Requests arrive and must be served in the order of arrival. With a list:

- adding at the back with `append` is O(1);
- but removing the front item with `pop(0)` shifts every remaining item one place to the left. That costs O(n) (lesson 4.1).

Serve n requests that way, and you spend O(n²) on shifting alone. For a few dozen items, you would never notice. For a breadth-first search over a million cells, it
is the difference between immediate and minutes.

## The idea: a line with two open ends

A *queue* adds at the back and removes from the front. Python's `collections.deque` ("double-ended queue") does both in O(1). It can also add and remove at the other
two ends: the front and the back.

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

**The price of fast ends is a slow middle.** Indexing `q[i]` near the middle of a deque is O(n). For a list, it is O(1). So the rule is easy:

- if you work at both ends, use a deque;
- if you index into the middle, use a list.

## The kinds of queue problems

### Serving in arrival order

The plainest use: tasks, requests or events that must be handled "first come, first served". Examples: a printer queue, a ticket system, a simulation of customers.
The code is just `append` to add and `popleft` to serve.

### Breadth-first search

This is the most important use, by far. *Breadth-first search* (BFS) explores a tree or graph level by level:

1. first, everything one step from the start;
2. then, everything two steps away;
3. and so on.

A queue makes that happen automatically, because things discovered earlier are processed earlier. You will use it for tree levels in lesson 17.2, and for shortest
paths in unweighted graphs in lesson 21.2.

### A moving time window

"How many events happened in the last 3,000 milliseconds?" is a queue problem when the events arrive in time order:

- new events join at the back;
- events that have become too old leave from the front.

Every event joins once and leaves at most once. So the total work is O(n), even though a single call might remove many old events. The worked problem Number of Recent
Calls below is this kind. It is a close relative of the sliding window of lesson 7.2.

### Both ends: the deque proper

Some algorithms need to add or remove at both ends:

- The sliding window maximum of lesson 10.4 keeps candidates in a deque, and removes them from either end.
- The 0-1 BFS of lesson 24.2 puts free moves at the front and costly ones at the back.

In both, the deque's O(1) ends are what make the algorithm fast.

### Building one structure from another

A favourite interview exercise asks you to build a queue with only stacks, or a stack with only queues. Nobody does this in real code. But it is a good test of whether
you understand both structures and can reason about amortized cost. Two of the worked problems below are exactly these.

## Spotting it in a problem

These signs point to a queue:

- "**in the order they arrive**", "**first come, first served**";
- "**level by level**";
- "**nearest first**" or "**fewest steps**" in an unweighted grid or graph;
- "**in the last t seconds**", when events come in time order.

If you also need to remove from the back, or add at the front, you need a deque, not a plain queue.

## Worked problems

### LeetCode 933 · Number of Recent Calls (Easy)

Design a class `RecentCounter` with one method, `ping(t)`. It records a request at time `t` milliseconds, and returns how many requests happened in the last 3,000
milliseconds: from `t − 3000` to `t`, inclusive. Every call uses a larger `t` than the call before.

**The promise that times only increase** is what makes this a queue problem. Keep the recent times in a deque, with the oldest at the front. When a new ping arrives:

1. Add its time at the back.
2. Remove times from the front while they are older than `t − 3000`.

Why removing them is safe: they are too old for this ping. Later pings have even larger times, so these times will be too old forever. Throwing them away loses nothing.

What is left in the deque is exactly the set of recent requests.

```python
--8<-- "dsa/worked/l10_2.py:lc933"
```

**Cost.** One ping can remove many old times, so its worst-case cost is O(n). But each time is added once and removed at most once over the whole run. So n pings cost
O(n) in total, which is O(1) amortized for each ping. The memory is limited by the number of pings in any 3,000-millisecond stretch.

The tests run the example from the problem, and compare the class with one that counts all past times on every ping.

### LeetCode 232 · Implement Queue using Stacks (Easy)

Build a first-in-first-out queue with `push`, `pop`, `peek` and `empty`. You may use only stack operations: push to the top, pop from the top, look at the top, check the
size.

**The idea.** A stack reverses order: what goes in first comes out last. Two stacks reverse it twice, which gives back the original order. So keep two stacks:

- an *inbox*, where every new item is pushed;
- an *outbox*, from which items are popped.

When the outbox is empty and someone wants the front item, pour the whole inbox into the outbox, one item at a time. The oldest item was at the bottom of the inbox. Now it
is on top of the outbox, ready to be served.

```python
--8<-- "dsa/u10_stacks.py:queue-two-stacks"
```

**The important rule: refill the outbox *only when it is empty*.** The items in the outbox are older than everything in the inbox. If you poured new items on top of them,
newer items would get in front of older ones.

**Cost.** One `pop` can cost O(n), when it causes a refill. But each item moves from the inbox to the outbox at most once in its life. So n operations cost O(n) in total:
O(1) amortized, by the argument of lesson 2.3. That amortized cost is exactly what LeetCode's follow-up asks for.

The tests run the problem's example, and compare the class with a list-based queue on random operations.

### LeetCode 225 · Implement Stack using Queues (Easy)

Now the reverse: build a last-in-first-out stack with `push`, `pop`, `top` and `empty`. You may use only queue operations: add at the back, remove from the front, look at
the front, check the size.

This time there is no amortized trick, because a queue never reverses anything.

**The idea:** keep the queue arranged so that its front is always the top of the stack. When a new item x is pushed:

1. Add x at the back.
2. Move every older item from the front to the back, one by one.

After that rotation, x is at the front, and the older items are behind it in their earlier order. Popping and peeking are then just the queue's front operations.

```python
--8<-- "dsa/worked/l10_2.py:lc225"
```

**Cost.** `push` costs O(n), because it rotates all the older items. `pop`, `top` and `empty` cost O(1).

**The alternative** makes `push` cheap and `pop` expensive instead: rotate everything except the last item at pop time. Which is better depends on whether pushes or pops
happen more often. That is a good point to raise in an interview.

LeetCode's follow-up asks for a version with one queue, which is what this is. The tests compare it with a list-based stack on random operations.

## Mistakes people make

1. **Using `list.pop(0)` for a large queue.** This is the classic mistake. It works, but each removal is O(n).
2. **Indexing into the middle of a deque in a loop.** This is the opposite trap: away from the ends, `q[i]` is O(n).
3. **In the two-stack queue, refilling the outbox while it still holds items.** This breaks the order.
4. **In time-window problems, forgetting that the window boundary is inclusive** (`t − 3000` itself counts). The answers are then off by one at the edges.

## Practice

--8<-- "practice-10.2.md"

## Check yourself

??? question "Why must the two-stack queue refill the outbox only when it's empty?"
    The items in the outbox are older than everything in the inbox. Pouring new items on top of them would put newer items in front of older ones.

??? question "In Number of Recent Calls, why is it safe to throw away times older than `t − 3000`?"
    Later pings have larger times, so their windows start even later. A time that is too old now stays too old forever.

??? question "What's the amortized cost of each operation in the two-stack queue, and why?"
    O(1). Each item is pushed to the inbox once, moved to the outbox once, and popped once. So n operations do O(n) work in total.

## Follow-ups interviewers ask

??? question "Why is your queue built from two stacks amortized O(1)?"
    Each item is pushed onto the input stack once, moved to the output stack once, and popped once. That is a constant amount of work for each item over its life.

??? question "What if you need a fixed-size queue that overwrites the oldest item?"
    Use a *circular buffer*: a list of size k and a head index, with positions taken modulo k. Every operation is O(1), and no memory is allocated after the start.

??? question "How would you make a queue safe to use from several threads?"
    Use `queue.Queue` in Python, which handles the locking. In an interview, it is enough to say that pushes and pops must be protected by a lock, or that you would
    use a lock-free structure.
<div class="done-box" data-lesson="10.2"></div>
