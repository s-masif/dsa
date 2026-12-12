# 19.1 Heaps and priority queues

*Core · about 55 minutes · builds on [4.1](../core/arrays.md), [17.1](binary-trees.md)*

Many programs keep a collection of things, and repeatedly need the *most urgent* one:

- the next event in a simulation;
- the task with the highest priority;
- the cheapest route found so far in a map search.

New things keep arriving while old ones are taken out. Two simple options both fail:

- A sorted list makes "take the smallest" immediate, but inserting into it costs O(n).
- An unsorted list makes inserting immediate, but finding the smallest costs O(n).

The *heap* is between them. It keeps the collection only partly sorted: just sorted enough that the smallest item is always on top. Both inserting and removing cost O(log n).

A structure that supports "add an item" and "take out the most urgent item" is called a *priority queue*. It is almost always built with a heap. Python provides one in the
`heapq` module.

This lesson shows how a heap works inside, which explains its costs, and how to use `heapq` without falling into its traps. The next lesson is about the problems that heaps solve.

## The idea: a tree that's only partly sorted

A *min-heap* is a binary tree with one rule:

> Every parent is less than or equal to its children.

Nothing is said about left versus right, or about cousins. That is what makes it so much cheaper to keep than full sorted order. But the rule is enough to guarantee that the
smallest item is at the root, because everything is at least as large as its parent, all the way up.

**The tree is also kept *complete*:** every level is full, except possibly the last, which is filled from the left. A complete tree can be stored in a plain list, with no
references at all. Put the root at position 0, and the levels one after another. Then:

- the children of position i are at **2i + 1** and **2i + 2**;
- its parent is at **(i − 1) // 2**.

A complete tree of n nodes has a height of about log₂ n. That is where the O(log n) costs come from.

### Push: add at the bottom, then sift up

To add an item:

1. Put it at the end of the list. That is the next free place on the bottom level.
2. It might be smaller than its parent, which breaks the rule. If so, swap it with its parent.
3. Keep swapping upwards while it is smaller than its parent.

That is called *sifting up*.

<div class="stepper" data-trace="heap-push"></div>

### Pop: move the last item to the root, then sift down

To take out the smallest item:

1. Remove the root.
2. To fill the hole, move the *last* item of the list to the root.
3. It is probably too large for that position. So swap it with its *smaller* child.
4. Keep swapping downwards until both its children are larger, or it reaches the bottom.

That is *sifting down*.

**Swapping with the smaller child is important.** If you swapped with the larger one, that larger child would become the parent of the smaller one, which breaks the rule.

```python
--8<-- "dsa/u19_heaps.py:min-heap"
```

**Cost.** Each sift follows a single path between the root and a leaf. So push and pop are **O(log n)**, and looking at the smallest item is **O(1)**.

The tests check the heap rule after every one of thousands of random operations.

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

**Five facts about it cause most of the bugs:**

1. **It is a *min*-heap only.** For a max-heap, push negated numbers, and negate them again when you pop.
2. **To order items by a priority, push tuples,** `(priority, item)`, because tuples compare by their first element first.
3. **Add a *tiebreak* when necessary.** If two priorities can be equal, and the items cannot be compared with each other (dictionaries, nodes), put a tiebreak in the middle, such
   as a counter. Then the comparison never reaches the items.
4. **`heapify` changes a whole list into a heap in O(n).** That is cheaper than n pushes, at O(n log n).
5. **The list is *not* sorted.** Only `h[0]` is guaranteed to be the smallest.

```pycon
>>> h = []
>>> heapq.heappush(h, (2, 0, "write tests")); heapq.heappush(h, (1, 1, "fix bug"))
>>> heapq.heappop(h)[2]
'fix bug'
```

## The kinds of heap problems

The next lesson goes through the patterns in detail. Here is the map:

| Kind | What the heap does |
| --- | --- |
| **Repeatedly take the most extreme item** | simulations where the largest or smallest item is removed, changed, and maybe put back. Last Stone Weight, below, is the simplest example. |
| **Keep the k best** | a heap of size k holds the k largest items seen so far. It is a *min*-heap, so the weakest of them is on top and easy to drop. That is "top k" and "k-th largest", including on a stream. Kth Largest Element in a Stream, below. |
| **Merge sorted sources** | a heap that holds the front item of each of k sorted lists always knows which list to take from next |
| **Two heaps for a middle** | a max-heap of the smaller half and a min-heap of the larger half keep the median available at all times |
| **Schedule by time or cost** | events ordered by time, tasks by deadline, and, most importantly, the cheapest unexplored route in Dijkstra's algorithm (lesson 24.1) |

## Spotting it in a problem

**Look for:** "**the k largest**", "**the k smallest**", "**k-th largest**", "**most frequent k**", "**closest k**", "**merge k sorted**", "**median of a stream**", and
simulations that repeatedly take "**the largest**" or "**the earliest**" item.

**The deeper sign** is a collection that *changes* while you keep asking for its extreme item. If the collection never changes, sorting once is simpler.

## Worked problems

### LeetCode 1046 · Last Stone Weight (Easy)

You have stones with given weights. Each turn, smash the two heaviest together:

- if they weigh the same, both are destroyed;
- otherwise, the lighter one is destroyed, and the heavier one loses that much weight.

Return the weight of the last stone left, or 0 if none are left.

Each turn needs the two largest items, and the result may go back into the collection. That is a heap problem. But it needs the *largest* items, and `heapq` is a min-heap.

1. Store every weight negated. The most negative number is the heaviest stone.
2. Pop twice, and smash.
3. Push back the difference, if there is one.

```python
--8<-- "dsa/worked/l19_1.py:lc1046"
```

**Cost.** `heapify` costs O(n). Each turn costs O(log n), and there are at most n − 1 turns. So the total is O(n log n).

Sorting the list again every turn, which is what the brute force in our tests does, is O(n² log n).

The only difficult part is the signs. Note the minus signs when popping and when pushing.

### LeetCode 703 · Kth Largest Element in a Stream (Easy)

Design a class that is given k and some starting numbers. Then it receives numbers one at a time, through `add(val)`. After each `add`, return the k-th largest number seen so far.

Keeping all the numbers sorted would make each `add` O(n).

**The neat idea:** keep only the k largest numbers seen so far, in a *min*-heap. The smallest of those k is exactly the k-th largest overall, and it is at the top of the heap.

When a new number arrives:

1. Push it.
2. If the heap now has more than k numbers, pop the smallest, because it can no longer be among the k largest.

```python
--8<-- "dsa/worked/l19_1.py:lc703"
```

**Cost.** Each `add` costs O(log k), and the heap uses O(k) memory, however many numbers arrive.

**Using a min-heap to keep the *largest* items surprises people at first.** But it is exactly correct: we need quick access to the weakest of the survivors, which is the one to throw
out next.

The tests replay the examples from the problem, and compare the class with sorting everything after each `add`.

## Mistakes people make

1. **Forgetting that `heapq` is a min-heap.** You get the smallest when you wanted the largest.
2. **Pushing tuples whose items cannot be compared.** It crashes when two priorities tie. Add a counter as a tiebreak.
3. **Treating the heap list as sorted,** for example reading `h[1]` as the second smallest. That is wrong: only `h[0]` is guaranteed.
4. **Pushing n items one by one when they are all available at the start.** It costs O(n log n), where `heapify` costs O(n).
5. **In "k largest" problems, using a max-heap of everything.** It costs O(n) memory and O(n log n) time. A min-heap of size k needs O(k) memory and O(n log k) time.

## Practice

--8<-- "practice-19.1.md"

## Check yourself

??? question "In a heap stored in a list, what are the children and parent of position 4?"
    Children 9 and 10; parent 1.

??? question "Why is a heap faster than a sorted list for 'insert, then take the minimum', repeated n times?"
    Each heap operation is O(log n), which gives O(n log n) in total. A sorted list needs O(n) for each insertion: O(n²) in total.

??? question "Why does Kth Largest in a Stream use a min-heap?"
    It holds the k largest values. The one that we need to see, and to throw out when a larger value arrives, is the smallest of them. A min-heap keeps that one on top.

## Follow-ups interviewers ask

??? question "Why is building a heap with heapify O(n) and not O(n log n)?"
    Most nodes are near the bottom, and they only sift down a short distance. Adding up the work level by level gives a sum that is O(n).

??? question "How do you change the priority of an item already in a heap?"
    heapq has no decrease-key. The usual method is to push a new entry, and ignore old ones when they are popped (lazy deletion), as Dijkstra does.

??? question "Kth Largest Element in a Stream: why a min-heap of size k?"
    Its top is the smallest of the k largest seen so far, which is exactly the k-th largest. Each new value is compared with the top, in O(log k).
<div class="done-box" data-lesson="19.1"></div>
