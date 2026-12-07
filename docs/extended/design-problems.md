# 35.1 Design problems: LRU and LFU caches

*Extended · about 45 minutes · builds on [5.1](../core/hash-maps.md), [11.2](../core/linked-list-techniques.md), [19.1](../trees/heaps.md)*

**You already know** hash maps, linked lists and heaps.

**After this lesson you'll be able to** design a class whose operations must each run in O(1) or O(log n), by combining
two structures that cover each other's weaknesses.

## The pattern

Design questions ("implement a cache", "a stack with min", "a time-based store") ask for several operations with cost
limits. One structure rarely does everything, so combine two:

| Need | Structure |
| --- | --- |
| Find by key in O(1) | Hash map |
| Keep an order and move items in O(1) | Doubly linked list (or `OrderedDict`) |
| Smallest / largest quickly | Heap |
| Sorted order with binary search | Sorted list |

## LRU cache

`get(key)` and `put(key, value)` in O(1); when full, evict the **least recently used** key. A hash map finds a key; a
doubly linked list keeps keys in order of use, so the oldest is at one end and any node can be moved to the other end
in O(1).

Python's `OrderedDict` is that combination, ready-made, and is often acceptable:

```python
--8<-- "dsa/u30_extended.py:lru-ordered"
```

Interviewers frequently ask for the structure itself. Dummy head and tail nodes (lesson 11.1) remove all edge cases:

```python
--8<-- "dsa/u30_extended.py:lru-manual"
```

## LFU cache

Evict the key used **least often**, breaking ties by least recent use. Keep, for each frequency, the keys with that
frequency in order of use, plus the smallest frequency present. Using a key moves it to the next frequency's list; the
minimum frequency only changes when its list empties or a new key arrives (frequency 1).

```python
--8<-- "dsa/u30_extended.py:lfu"
```

All three caches are checked against simple reference models (lists and timestamps) over thousands of random operation
sequences.

## How to approach any design question

1. List the operations and the required cost of each.
2. For each operation, name the structure that does it cheaply.
3. Decide what must stay in sync between the structures, and update both in every operation.
4. Walk through a short sequence of calls on the whiteboard before coding.

## Practice

--8<-- "practice-35.1.md"

<div class="done-box" data-lesson="35.1"></div>
