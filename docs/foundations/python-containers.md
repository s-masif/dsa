# 1.2 Python's built-in containers and their costs

*Core · about 30 minutes · builds on [1.1](python-references.md)*

Python gives you five containers that cover almost every algorithm in this handbook:

- the list;
- the dictionary;
- the set;
- the deque;
- the heap.

At first they seem interchangeable, because you can put items into all of them and take items out. But each one is fast at some things and slow
at others. When a correct solution is too slow, the most common reason is the wrong container. This lesson introduces the five containers and gives
their costs. You will come back to these costs in every later lesson.

!!! note "About the cost words"
    This lesson uses two words for costs. "Constant" means *the cost does not grow with the size of the container*. "Linear" means *the cost grows
    in proportion to the size*. Lessons 2.1 to 2.3 make these words exact and introduce the notation O(1) and O(n). For now, read O(1) as
    "constant" and O(n) as "linear".

## Why the choice matters

Suppose that 100,000 user IDs arrive, one at a time. For each ID, you must check whether you saw it before.

```python
seen = []
for uid in incoming:
    if uid in seen:      # walks through the whole list in the worst case
        ...
    seen.append(uid)
```

On a list, `uid in seen` compares `uid` with the items one by one. The list grows to 100,000 items, so later checks each look at up to 100,000 items.
In total, that is billions of comparisons.

Now change one line: use `seen = set()` and `seen.add(uid)`. Then each check takes constant time on average, and the loop finishes almost at once.

The algorithm did not change at all. Only the container changed, and the container decided the cost.

## The five containers you'll use most

- A **`list`** is a row of numbered slots. It keeps the order of its items. You can go to any position immediately. It is cheap to grow or shrink at
  the end.
- A **`dict`** (dictionary) is like a phone book. You look up a *key* and get a *value* back, quickly. It is the tool for counting, and for remembering
  where you saw something.
- A **`set`** is a bag of different items. It answers "is x in here?" quickly, and it removes duplicates automatically.
- A **`collections.deque`** is like a line of people that is open at both ends. It is cheap to add or remove an item at either end. It is the tool for
  queues (lesson 10.2).
- **`heapq`** changes a normal list into a pile where the smallest item is always on top. Use it when you need the smallest item again and again while
  new items keep arriving (lesson 19.1).

## What each operation costs

The tables below give the costs in CPython, which is the standard Python. The costs come from the official
[time-complexity page](https://docs.python.org/3/library/time-complexity.html). In the tables, n is the number of items in the container.

You do not need to memorise the tables now. Come back to them when you need a cost. The pattern behind them is what is important:

- lists are fast at the end and slow in the middle;
- containers based on hashing (dict and set) are fast at finding things;
- deques are fast at both ends;
- heaps are fast at the smallest item.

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

The *worst* case for a hash lookup is linear. It happens when many keys *collide*, which means that they get the same position. With the built-in key
types this is very rare, so interview answers use the average case. When someone asks, say "average O(1)".

Since Python 3.7, a dict remembers the order in which you inserted its keys. When you go through a dict, the keys come in the order in which they were
first added:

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

`Counter` is a special kind of dict for counting. You will use it often from lesson 5.2.

## Mistakes people make

Learn to see these slow patterns immediately. Each one has a simple fix:

| Slow pattern | Why it is slow | Fix |
| --- | --- | --- |
| `if x in some_list` inside a loop | linear time for each check | build a `set` once, and check the set |
| `lst.pop(0)` to use a list as a queue | linear time for each removal | use a `deque` and `popleft()` |
| `lst.insert(0, x)` again and again | linear time each time | use `deque.appendleft`, or append everything and reverse once at the end |
| `result = result + [x]` in a loop | copies the whole list each time | use `result.append(x)` |
| `s = s + ch` in a loop to build a long string | can copy the whole string each time (lesson 4.2) | collect the pieces in a list and join them once |
| `min(lst)` inside a loop over the same list | linear time for each call | keep a running minimum, as in lesson 0.2, or use a heap |

## Choosing a container

Choose by the question that you need to ask:

- "Have I seen this?" → a set.
- "How many times?" or "Where did I see it?" → a dictionary or a `Counter`.
- First in, first out → a deque.
- The smallest or largest item, again and again, while items keep arriving → `heapq`.
- Positions and order → a list.

## Check yourself

??? question "Why is `x in my_set` fast but `x in my_list` slow?"
    A set calculates, from the hash of `x`, where `x` would be stored, and it looks only there (plus rare collisions). A list has no such shortcut, so it
    compares `x` with the items one by one.

??? question "You need to repeatedly remove the first element of a sequence of a million items. What do you use?"
    A `collections.deque` with `popleft()`, which takes constant time. With a list, each `pop(0)` shifts every remaining item. A million removals would then
    take approximately a million × a million / 2 shifts.

<div class="done-box" data-lesson="1.2"></div>
