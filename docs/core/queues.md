# 10.2 Queues and deques

*Core · about 20 minutes · builds on [10.1](stacks.md)*

**You already know** stacks (last in, first out) and that `list.pop(0)` is O(n).

**After this lesson you'll be able to** use a queue (first in, first out) with `collections.deque`, and build a queue
from two stacks with O(1) amortized operations.

## The problem

Requests arrive and must be served **in arrival order**. With a list, `append` adds at the end in O(1), but removing
the front with `pop(0)` shifts every remaining item: O(n) per request (lesson 4.1).

## The idea: a line with two open ends

A **queue** adds at the back and removes from the front. Python's `collections.deque` (double-ended queue) does both
in O(1), and also adds and removes at the opposite ends.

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

| Operation | list | deque |
| --- | --- | --- |
| add / remove at the back | O(1) | O(1) |
| add / remove at the front | O(n) | O(1) |
| index in the middle | O(1) | O(n) |

Queues are the engine of **breadth-first search** (lessons 17.2 and 21.2): process things in the order they were
discovered.

## A queue from two stacks

A classic interview exercise: implement a queue using only stacks. Push into an *inbox* stack. To pop, take from an
*outbox* stack; when the outbox is empty, pour the whole inbox into it, which reverses the order so the oldest item
ends on top.

```python
--8<-- "dsa/u10_stacks.py:queue-two-stacks"
```

A single pop can cost O(n) when it triggers a refill, but **each item is moved from inbox to outbox at most once**, so
n operations cost O(n) in total: **O(1) amortized** per operation (the argument of lesson 2.3). We checked it
against a list-based queue on 5,000 random operations.

## Common mistakes

- Using `list.pop(0)` in a loop over a large queue: O(n²) overall.
- Indexing into a deque's middle in a loop: `dq[i]` is O(n) away from the ends.
- Refilling the outbox when it still has items: breaks the order.

## When to reach for it

- Process items **in the order they arrive**: tasks, BFS frontiers, "recent requests in the last t seconds".
- Need to add or remove at **both ends**: a deque (sliding window maximum, lesson 10.4; 0-1 BFS, lesson 24.2).

## Practice

--8<-- "practice-10.2.md"

## Quick check

??? question "Why must the two-stack queue refill the outbox only when it's empty?"
    Items in the outbox are older than everything in the inbox. Pouring new items on top of them would put newer
    items in front of older ones.

<div class="done-box" data-lesson="10.2"></div>
