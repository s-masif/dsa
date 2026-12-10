# 19.1 Heaps and priority queues

*Core · about 55 minutes · builds on [4.1](../core/arrays.md), [17.1](binary-trees.md)*

Many programs keep a collection of things and repeatedly need the *most urgent* one: the next event in a simulation, the task with
the highest priority, the cheapest route found so far in a map search. New things keep arriving while old ones are taken out. A sorted
list makes "take the smallest" instant, but inserting into it costs O(n). An unsorted list makes inserting instant, but finding the
smallest costs O(n). The *heap* sits in between: it keeps the collection only partly sorted, just sorted enough that the smallest item
is always on top, and both inserting and removing cost O(log n).

A structure that supports "add an item" and "take out the most urgent item" is called a *priority queue*, and the heap is how it's
almost always built. Python provides one in the `heapq` module. This lesson shows how a heap works inside, which explains its costs,
and how to use `heapq` without tripping over its quirks. The next lesson is about the problems heaps solve.

## The idea: a tree that's only partly sorted

A *min-heap* is a binary tree with one rule: every parent is less than or equal to its children. Nothing is said about left versus
right, or about cousins, which is what makes it so much cheaper to maintain than full sorted order. But the rule is enough to guarantee
that the smallest item is at the root, since everything is at least as large as its parent, all the way up.

The tree is also kept *complete*: every level is full, except possibly the last, which is filled from the left. A complete tree can be
stored in a plain list with no references at all. Put the root at position 0 and the levels one after another; then the children of
position i are at **2i + 1** and **2i + 2**, and its parent is at **(i − 1) // 2**. A complete tree of n nodes has a height of about
log₂ n, which is where the O(log n) costs come from.

### Push: add at the bottom, then sift up

To add an item, put it at the end of the list, which is the next free spot on the bottom level. It might be smaller than its parent,
breaking the rule, so swap it with its parent, and keep swapping upwards while it's smaller than its parent. That's called *sifting up*.

<div class="stepper" data-trace="heap-push"></div>

### Pop: move the last item to the root, then sift down

To take out the smallest item, remove the root. To fill the hole, move the *last* item of the list to the root. It's probably too
large for that position, so swap it with its *smaller* child, and keep swapping downwards until both its children are larger or it reaches
the bottom. That's *sifting down*. Swapping with the smaller child matters: if you swapped with the larger one, that larger child would
become the parent of the smaller one, breaking the rule.

```python
--8<-- "dsa/u19_heaps.py:min-heap"
```

Each sift follows a single path between the root and a leaf, so push and pop are **O(log n)**, and peeking at the smallest item is
**O(1)**. The tests check the heap rule after every one of thousands of random operations.

## Python's heapq

`heapq` runs exactly this algorithm on an ordinary Python list:

```pycon
>>> import heapq
>>> h = []
>>> for x in [5, 1, 4, 2]:
...     heapq.heappush(h, x)
...
>>> h[0]                          # peek
1
>>> heapq.heappop(h), heapq.heappop(h)
(1, 2)
>>> data = [9, 3, 7, 1]
>>> heapq.heapify(data)           # O(n), in place
>>> data[0]
1
>>> heapq.nlargest(2, [5, 1, 4, 2])
[5, 4]
```

A few facts about it cause most of the bugs. It's a *min*-heap only. For a max-heap, push negated numbers and negate them again when you
pop. To order items by a priority, push tuples, `(priority, item)`, because tuples compare by their first element first. If two
priorities can be equal and the items can't be compared with each other (dictionaries, nodes), add a *tiebreak* in the middle, such as a
counter, so the comparison never reaches the items. `heapify` turns a whole list into a heap in O(n), which is cheaper than n pushes at
O(n log n). And the list is *not* sorted: only `h[0]` is guaranteed to be the smallest.

```pycon
>>> h = []
>>> heapq.heappush(h, (2, 0, "write tests")); heapq.heappush(h, (1, 1, "fix bug"))
>>> heapq.heappop(h)[2]
'fix bug'
```

## The kinds of heap problems

The next lesson goes through the patterns in detail, but here's the map.

**Repeatedly take the most extreme item.** Simulations where the largest or smallest item is removed, changed, and maybe put back. Last
Stone Weight below is the simplest example.

**Keep the k best.** A heap of size k holds the k largest items seen so far (a *min*-heap, so the weakest of them is on top and easy to
drop). That's "top k" and "k-th largest", including on a stream. Kth Largest Element in a Stream below is this kind.

**Merge sorted sources.** A heap holding the front item of each of k sorted lists always knows which list to take from next.

**Two heaps for a middle.** A max-heap of the smaller half and a min-heap of the larger half keep the median available at all times.

**Schedule by time or cost.** Events ordered by time, tasks by deadline, and, most importantly, the cheapest unexplored route in
Dijkstra's algorithm (lesson 24.1).

## Spotting it in a problem

Look for "**the k largest**", "**the k smallest**", "**k-th largest**", "**most frequent k**", "**closest k**", "**merge k sorted**",
"**median of a stream**", and for simulations that repeatedly take "**the largest**" or "**the earliest**" item. The deeper signal is a
collection that *changes* while you keep asking for its extreme item. If the collection never changes, sorting once is simpler.

## Worked problems

### LeetCode 1046 · Last Stone Weight (Easy)

You have stones with given weights. Each turn, smash the two heaviest together. If they weigh the same, both are destroyed; otherwise the
lighter is destroyed and the heavier loses that much weight. Return the weight of the last stone left, or 0 if none are left.

Each turn needs the two largest items, and the result may go back into the collection. That's a heap problem, but it needs the *largest*
items, and `heapq` is a min-heap. So store every weight negated: the most negative number is the heaviest stone. Pop twice, smash, and push
back the difference if there is one.

```python
--8<-- "dsa/worked/l19_1.py:lc1046"
```

`heapify` costs O(n), and each turn costs O(log n), with at most n − 1 turns, so the total is O(n log n). Re-sorting the list every turn, which
is what the brute force in our tests does, is O(n² log n). Keeping track of signs is the only fiddly part: note the minus signs when popping and
when pushing.

### LeetCode 703 · Kth Largest Element in a Stream (Easy)

Design a class that is given k and some starting numbers, and then receives numbers one at a time through `add(val)`. After each `add`, return
the k-th largest number seen so far.

Keeping all the numbers sorted would make each `add` O(n). The neat idea is to keep only the k largest numbers seen so far, in a *min*-heap.
The smallest of those k is exactly the k-th largest overall, and it's at the top of the heap. When a new number arrives, push it; if the heap
now has more than k numbers, pop the smallest, because it can no longer be among the k largest.

```python
--8<-- "dsa/worked/l19_1.py:lc703"
```

Each `add` costs O(log k), and the heap uses O(k) memory, however many numbers arrive. Using a min-heap to keep the *largest* items surprises
people at first, but it's exactly right: we need quick access to the weakest of the survivors, the one to throw out next. The tests replay the
examples from the problem and compare the class with sorting everything after each `add`.

## Mistakes people make

Forgetting that `heapq` is a min-heap gives the smallest when you wanted the largest. Pushing tuples whose items can't be compared crashes when
two priorities tie; add a counter as a tiebreak. Treating the heap list as sorted, for example by reading `h[1]` as the second smallest, is wrong:
only `h[0]` is guaranteed. Pushing n items one by one when they're all available at the start costs O(n log n) where `heapify` costs O(n). And in
"k largest" problems, using a max-heap of everything costs O(n) memory and O(n log n) time, where a min-heap of size k needs O(k) memory and O(n log k)
time.

## Practice

--8<-- "practice-19.1.md"

## Check yourself

??? question "In a heap stored in a list, what are the children and parent of position 4?"
    Children 9 and 10; parent 1.

??? question "Why is a heap faster than a sorted list for 'insert, then take the minimum', repeated n times?"
    Each heap operation is O(log n), giving O(n log n) in total; a sorted list needs O(n) per insertion, O(n²) in total.

??? question "Why does Kth Largest in a Stream use a min-heap?"
    It holds the k largest values, and the one we need to see and, when a larger value arrives, to throw out is the smallest of them, which a
    min-heap keeps on top.

## Follow-ups interviewers ask

??? question "Why is building a heap with heapify O(n) and not O(n log n)?"
    Most nodes are near the bottom and only sift down a short distance. Adding up the work level by level gives a sum that's O(n).

??? question "How do you change the priority of an item already in a heap?"
    heapq has no decrease-key. The usual trick is to push a new entry and ignore stale ones when they're popped (lazy deletion), as Dijkstra does.

??? question "Kth Largest Element in a Stream: why a min-heap of size k?"
    Its top is the smallest of the k largest seen so far, which is exactly the k-th largest. Each new value is compared with the top in O(log k).
<div class="done-box" data-lesson="19.1"></div>
