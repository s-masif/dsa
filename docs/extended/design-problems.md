# 35.1 Design problems: LRU and LFU caches

*Extended · about 70 minutes · builds on [5.1](../core/hash-maps.md), [11.1](../core/linked-lists.md), [19.1](../trees/heaps.md)*

Some interview problems don't ask you to compute an answer. They ask you to *design a class*: a cache, a set with random access, a system
that tracks journeys. Each method has a cost it must meet, usually O(1) or O(log n), and the difficulty is that no single data structure does
everything required. A hash map finds things instantly but has no order. A linked list keeps order but can't find anything quickly. A heap
knows the smallest item but nothing else.

The way through is almost always the same: combine two structures so that each covers the other's weakness, and keep them in step in every
method. This lesson shows that pattern on its most famous example, the least-recently-used cache, then on harder and easier variations.

## The pattern

Start by listing the operations and the cost each must have. Then, for each operation, name the structure that does it cheaply. Finding by key in
O(1) means a hash map. Keeping an order and moving items within it in O(1) means a doubly linked list, or Python's `OrderedDict`, which is one built
in. Getting the smallest or largest quickly means a heap. Keeping things sorted with binary search means a sorted list. Picking a random element in
O(1) means a plain Python list, indexed by position. Then decide what has to stay in sync between the structures, and update all of them in every
method. Finally, walk through a short sequence of calls by hand before writing code.

## LRU cache

A least-recently-used cache stores up to `capacity` key-value pairs. `get(key)` returns a value (or −1) and counts as a use; `put(key, value)` inserts
or updates, and when the cache is full, evicts the key that was used *least recently*. Both must be O(1).

A hash map finds a key in O(1), but it can't tell you which key is the oldest. A list ordered by use can, but finding a key in it is O(n). A *doubly*
linked list ordered by use, with the hash map pointing straight at each key's node, does both: the oldest key is at one end, and any node can be unlinked
and moved to the other end in O(1), because it knows both its neighbours.

Python's `OrderedDict` is exactly that combination, ready-made, and in many interviews it's an acceptable answer:

```python
--8<-- "dsa/u30_extended.py:lru-ordered"
```

Interviewers frequently ask for the structure itself, though. Dummy head and tail nodes (lesson 11.1) remove every special case: there's always a node
before and after any real node, so unlinking and appending never need `if` checks.

```python
--8<-- "dsa/u30_extended.py:lru-manual"
```

## LFU cache

A least-*frequently*-used cache evicts the key used the fewest times, breaking ties by least recent use. Now the order is two-level: first by count, then
by recency. Keep, for each count, the keys with that count in order of use (an `OrderedDict` per count), and remember the smallest count present. Using a key
moves it from its count's list to the next count's list. The smallest count only changes in two ways: it goes up by one when its list empties because its
last key was used, and it resets to 1 when a new key arrives.

```python
--8<-- "dsa/u30_extended.py:lfu"
```

Every operation is O(1). All the caches in this lesson are checked against simple reference models, lists and timestamps, over thousands of random operation
sequences, and the LRU cache against TheAlgorithms' implementation too.

## The kinds of design problems

**Caches.** LRU, LFU, caches with time-to-live. Hash map plus ordered structure.

**Sets and maps with extra powers.** A set with O(1) random choice (hash map plus list), a map built by hand (buckets, lesson 5.1), a stack with its minimum
(lesson 10.1).

**Aggregating events.** Systems that record events and answer questions about them: average journey times, hit counters, time-based key-value stores. Usually
a hash map from a key to running totals, or to a sorted list searched with binary search.

**Streams with order statistics.** Medians, k-th largest, top k: heaps (lessons 19.1 and 19.2).

## Spotting it in a problem

The problem says "**design**" or "**implement**" a class, lists its methods, and states their required costs, often "**in O(1) average time**". Read the costs
first; they tell you which structures you need.

## Worked problems

### LeetCode 146 · LRU Cache (Medium) and 460 · LFU Cache (Hard)

These are the classes above. For LRU, the sentence to say is "a hash map from key to node, plus a doubly linked list in order of use, with dummy ends". For LFU,
it's "a list per use count, plus the minimum count, which only changes when its list empties or a new key arrives". The tests replay the problems' examples and compare
the classes with slow reference models on random sequences. (In our code, `put` and `get` are named as in LeetCode.)

### LeetCode 706 · Design HashMap (Easy)

Build a hash map with `put`, `get` and `remove` without using a built-in dictionary.

This is lesson 5.1's hash map in its simplest form: a fixed array of buckets, each a list of key-value pairs, with the bucket chosen by `key % number of buckets`.
`put` overwrites an existing key or appends a new pair; `get` searches one bucket; `remove` deletes a pair by swapping it with the bucket's last pair and popping, which
avoids shifting.

```python
--8<-- "dsa/worked/l35_1.py:lc706"
```

With keys spread over 1024 buckets, each bucket stays short, so operations are O(1) on average. The keys are at most 10⁶ and there are at most 10⁴ calls, so a fixed
size is enough here; a general-purpose map would grow its bucket array as it fills, as lesson 5.1's does. The tests deliberately use keys that land in the same bucket
(1, 1025, 2049) and compare with Python's `dict`.

### LeetCode 380 · Insert Delete GetRandom O(1) (Medium)

Design a set with `insert`, `remove` and `getRandom`, all in O(1) on average, where `getRandom` returns each current element with equal probability.

A hash set handles insert and remove, but it can't pick a random element in O(1). A Python list can, with `random.choice`, but removing from the middle of a list is
O(n). Combine them: keep the values in a list, and a dictionary from each value to its position in the list. To remove a value, move the *last* value into its slot,
update that value's position, and pop the end. Order in the list doesn't matter, so this swap is allowed, and it makes removal O(1).

```python
--8<-- "dsa/worked/l35_1.py:lc380"
```

Every operation is O(1) on average. The order of the two assignments in `remove` matters when the removed value *is* the last one: the code still works, because it
writes the last value into its own slot and then deletes it, and it's worth checking that case by hand. Since `getRandom` is random, the tests compare `insert` and `remove`
with a plain set, and check separately that `getRandom` returns each element about equally often.

### LeetCode 1396 · Design Underground System (Medium)

Customers check in at one station and check out at another. Design `checkIn(id, station, t)`, `checkOut(id, station, t)` and `getAverageTime(start, end)`, which returns
the average journey time between two stations over all completed journeys.

Two dictionaries do it. One maps a customer who is currently travelling to where and when they checked in. The other maps a pair (start, end) to two running totals,
the total time and the number of journeys. Checking out removes the customer from the first dictionary and adds the journey to the second. The average is then one
division.

```python
--8<-- "dsa/worked/l35_1.py:lc1396"
```

Every method is O(1). Keeping running totals instead of a list of journey times is the key decision: the average never needs the individual journeys again. The tests
replay the problem's examples (comparing averages within 10⁻⁵, the precision LeetCode uses) and compare with a version that stores every journey.

## Mistakes people make

Forgetting to update *both* structures in some method is the classic bug: a key removed from the list but not the map, or the other way round. Using a singly linked list
for an LRU cache makes removal O(n), because you can't reach the previous node. In LFU, forgetting to reset the minimum count to 1 on insertion evicts the wrong key. In
Insert Delete GetRandom, removing the value and then trying to update the moved value's position in the wrong order corrupts the map when the value is the last one. And
storing every event when only totals are needed wastes memory and time.

## Practice

--8<-- "practice-35.1.md"

## Check yourself

??? question "Why does an LRU cache need a doubly linked list rather than a singly linked one?"
    To unlink a node in O(1) you need its previous node, which only a doubly linked list gives you directly.

??? question "When does the minimum count in an LFU cache change?"
    It goes up by one when the list for the minimum count becomes empty because its last key was used, and it resets to 1 when a new key is inserted.

??? question "How does Insert Delete GetRandom remove a value from the middle of the list in O(1)?"
    It moves the last value into the removed value's slot, updates that value's stored position, and pops the end of the list.

## Follow-ups interviewers ask

??? question "Why does the LRU cache need a doubly linked list, not a singly linked one?"
    To remove a node from the middle in O(1) you need its previous node. A doubly linked list gives that; a singly linked one would need a search.

??? question "Can Python's OrderedDict replace your linked list?"
    Yes: move_to_end on access and popitem(last=False) to evict give an LRU cache in a few lines. Interviewers often want the hand-built version, so
    mention both.

??? question "How would you make the cache safe for several threads?"
    Protect every operation with a lock, since even a 'get' changes the recency order. Finer locking or sharding by key helps under heavy load.
<div class="done-box" data-lesson="35.1"></div>
