# 1.2 Python's built-in containers and their costs

*Core · about 30 minutes · builds on [1.1](python-references.md)*

**You already know** that names point at objects and that lists, dicts and sets are mutable.

**After this lesson you'll be able to** pick the right built-in container for a job and say roughly how much each
operation costs. You'll use this table in every later lesson.

!!! note "About the cost words"
    This lesson uses "constant" to mean *the cost doesn't grow with the size of the container*, and "linear" to
    mean *the cost grows in proportion to the size*. Lessons 2.1 to 2.3 make these words precise and introduce the
    notation O(1) and O(n). For now, read O(1) as "constant" and O(n) as "linear".

## The problem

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
constant time on average, and the loop finishes almost instantly. **The container you choose decides the cost.**

## The five containers you'll use most

| Container | Think of it as | Use it when you need |
| --- | --- | --- |
| `list` | A row of numbered slots | Order, position-based access, adding/removing at the end |
| `dict` | A phone book: key → value | Fast lookup by key; counting; remembering where you saw something |
| `set` | A bag of distinct items | Fast "is x in here?"; removing duplicates |
| `collections.deque` | A line of people, open at both ends | Adding/removing at **both** ends (queues, lesson 10.2) |
| `heapq` on a list | A pile where the smallest is always on top | Repeatedly taking the smallest item (lesson 19.1) |

## What each operation costs

These are the costs in CPython, the standard Python, as documented in the official
[time-complexity page](https://docs.python.org/3/library/time-complexity.html). "n" is the number of items in the
container; "k" is the size of the other argument.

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

## Common mistakes

| Slow pattern | Cost | Better |
| --- | --- | --- |
| `if x in some_list` inside a loop | linear per check | Build a `set` once, then check the set |
| `lst.pop(0)` to use a list as a queue | linear per pop | `collections.deque` and `popleft()` |
| `lst.insert(0, x)` repeatedly | linear per insert | `deque.appendleft`, or append then reverse once |
| `result = result + [x]` in a loop | linear per step (copies the list) | `result.append(x)` |
| `s = s + ch` for a long string in a loop | can be linear per step (lesson 4.2) | Collect pieces in a list, then `"".join(pieces)` |
| `min(lst)` inside a loop over the same list | linear per call | Keep a running minimum (lesson 0.2) or use a heap |

## When to use what

- Need **"have I seen this?"** → `set`.
- Need **"how many times?"** or **"where did I see it?"** → `dict` / `Counter`.
- Need **first-in-first-out** → `deque`.
- Need **the smallest (or largest) item, again and again, while items keep arriving** → `heapq`.
- Need **positions and order** → `list`.

## Quick check

??? question "Why is `x in my_set` fast but `x in my_list` slow?"
    A set computes where `x` would be stored from its hash and looks only there (plus rare collisions). A list has no
    such shortcut, so it compares `x` with items one by one.

??? question "You need to repeatedly remove the first element of a sequence of a million items. What do you use?"
    A `collections.deque` with `popleft()`, which is constant time. With a list, each `pop(0)` shifts every remaining
    item, so a million removals would take on the order of a million × a million / 2 shifts.

<div class="done-box" data-lesson="1.2"></div>
