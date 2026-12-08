# 1.2 Python's built-in containers and their costs

*Core · about 30 minutes · builds on [1.1](python-references.md)*

Python gives you five containers that cover nearly every algorithm in this handbook: the list, the dictionary, the set, the deque and the
heap. They look interchangeable at first, since you can put items into all of them and take items out, but each one is fast at some
things and slow at others, and choosing the wrong one is the most common reason a correct solution is too slow. This lesson introduces the
five and gives you their costs, which you'll come back to in every later lesson.

!!! note "About the cost words"
    This lesson uses "constant" to mean *the cost doesn't grow with the size of the container*, and "linear" to
    mean *the cost grows in proportion to the size*. Lessons 2.1 to 2.3 make these words precise and introduce the
    notation O(1) and O(n). For now, read O(1) as "constant" and O(n) as "linear".

## Why the choice matters

Suppose you must check, for each of 100,000 incoming user IDs, whether you have seen it before.

```python
seen = []
for uid in incoming:
    if uid in seen:      # walks through the whole list in the worst case
        ...
    seen.append(uid)
```

`uid in seen` on a list compares against items one by one. With 100,000 IDs, later checks each scan up to 100,000
items: billions of comparisons in total. Changing one line, `seen = set()` and `seen.add(uid)`, makes each check
constant time on average, and the loop finishes almost instantly. The algorithm didn't change at all; the container did, and
the container decided the cost.

## The five containers you'll use most

A `list` is a row of numbered slots. It keeps order, lets you jump to any position instantly, and is cheap to grow or shrink at the end.
A `dict` is like a phone book: you look things up by a key and get a value back, quickly, which makes it the tool for counting and for
remembering where you saw something. A `set` is a bag of distinct items that answers "is x in here?" quickly and removes duplicates for free.
A `collections.deque` is a line of people open at both ends, cheap to add to or remove from at either end, which makes it the tool for queues
(lesson 10.2). And `heapq` turns a plain list into a pile where the smallest item is always on top, for when you repeatedly need the smallest
item while new ones keep arriving (lesson 19.1).

## What each operation costs

The tables below give the costs in CPython, the standard Python, as documented in the official
[time-complexity page](https://docs.python.org/3/library/time-complexity.html). Here n is the number of items in the container. These are
tables because you'll come back to look things up in them; there's no need to memorise them all now. The pattern behind them is what matters:
lists are fast at the end and slow in the middle, hash-based containers are fast at finding things, deques are fast at both ends, and heaps
are fast at the smallest item.

### list

| Operation | Cost | Why |
| --- | --- | --- |
| `a[i]`, `a[i] = x`, `len(a)` | constant | Slots are numbered; Python jumps straight to slot i |
| `a.append(x)`, `a.pop()` | constant (append: on average, lesson 2.3) | Only the end changes |
| `a.insert(i, x)`, `a.pop(i)`, `del a[i]` | linear in the items after i | Every later item shifts by one |
| `a.pop(0)`, `a.insert(0, x)` | linear | Every item shifts |
| `x in a`, `a.index(x)`, `a.count(x)`, `a.remove(x)`, `min(a)`, `max(a)` | linear | Must look at items one by one |
| `a[i:j]` | linear in j − i | Copies that many items into a new list |
| `a + b` | linear in len(a) + len(b) | Builds a new list |
| `a.sort()`, `sorted(a)` | n log n (lesson 15.1) | Comparison sorting |

### dict and set

| Operation | Average cost | Note |
| --- | --- | --- |
| `d[key]`, `d[key] = v`, `key in d`, `del d[key]` | constant | Uses the key's hash (lesson 5.1) |
| `s.add(x)`, `x in s`, `s.discard(x)` | constant | Same mechanism as dict |
| iterate, copy | linear | Visits every item |
| `s1 & s2` (intersection) | linear in the smaller set | Checks each item of the smaller one |

The *worst* case for a hash lookup is linear, when many keys collide. With built-in key types this is rare enough
that interview answers use the average case; say "average O(1)" when asked.

Since Python 3.7, a dict remembers insertion order: iterating gives keys in the order they were first added.

```pycon
>>> d = {}
>>> d["b"] = 1; d["a"] = 2; d["b"] = 3
>>> list(d)
['b', 'a']
```

### deque and heapq

| Operation | Cost |
| --- | --- |
| `dq.append(x)`, `dq.appendleft(x)`, `dq.pop()`, `dq.popleft()` | constant |
| `dq[i]` near the middle | linear (fast only near the ends) |
| `heapq.heappush(h, x)`, `heapq.heappop(h)` | log n (lesson 19.1) |
| `h[0]` (peek at the smallest) | constant |
| `heapq.heapify(lst)` | linear |

## See it in code

```pycon
>>> from collections import deque, Counter
>>> q = deque([1, 2, 3])
>>> q.appendleft(0); q.append(4)
>>> q.popleft(), q.pop()
(0, 4)
>>> q
deque([1, 2, 3])
>>> Counter("banana")
Counter({'a': 3, 'n': 2, 'b': 1})
>>> import heapq
>>> h = [5, 1, 4]
>>> heapq.heapify(h)
>>> heapq.heappop(h), heapq.heappop(h)
(1, 4)
```

`Counter` is a dict subclass for counting; you'll use it constantly from lesson 5.2.

## Mistakes people make

The slow patterns are worth recognising on sight. Writing `if x in some_list` inside a loop costs linear time per check; build a `set` once and check
the set instead. Using `lst.pop(0)` to treat a list as a queue costs linear time per removal; use a `deque` and `popleft()`. Calling `lst.insert(0, x)`
over and over is linear each time; use `deque.appendleft`, or append everything and reverse once at the end. Writing `result = result + [x]` in a loop
copies the whole list every time; use `result.append(x)`. Building a long string with `s = s + ch` in a loop can also copy on every step (lesson 4.2);
collect the pieces in a list and join them once. And calling `min(lst)` inside a loop over the same list is linear per call; keep a running minimum, as
in lesson 0.2, or use a heap.

## Choosing a container

If you need to ask "have I seen this?", use a set. If you need "how many times?" or "where did I see it?", use a dictionary or a `Counter`. If you need
first-in, first-out, use a deque. If you need the smallest or largest item again and again while items keep arriving, use `heapq`. And if you need
positions and order, use a list.

## Check yourself

??? question "Why is `x in my_set` fast but `x in my_list` slow?"
    A set computes where `x` would be stored from its hash and looks only there (plus rare collisions). A list has no
    such shortcut, so it compares `x` with items one by one.

??? question "You need to repeatedly remove the first element of a sequence of a million items. What do you use?"
    A `collections.deque` with `popleft()`, which is constant time. With a list, each `pop(0)` shifts every remaining
    item, so a million removals would take on the order of a million × a million / 2 shifts.

<div class="done-box" data-lesson="1.2"></div>
