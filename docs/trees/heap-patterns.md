# 19.2 Heap patterns

*Core · about 70 minutes · builds on [11.2](../core/linked-list-techniques.md), [15.3](../recursion/quicksort.md), [19.1](heaps.md)*

The last lesson showed what a heap is and how `heapq` works. This one is about where heaps earn their place. In interviews, heap
problems almost always use one of a handful of patterns, and once you know them, the hard part of a heap problem is usually just
recognising which pattern it is. We'll go through the patterns one at a time, each with its code and its cost, and then work through
problems that use them, including two of the classic Hard problems.

## Pattern 1: top k with a heap of size k

To keep the k *largest* values from a long list or a stream, keep a *min*-heap of at most k values. Its top is the smallest of the
current top k, the weakest survivor. When a new value arrives, push it; if the heap now holds k + 1 values, pop the smallest, which can't
be in the top k.

```python
--8<-- "dsa/u19_heaps.py:top-k"
```

This takes **O(n log k) time and O(k) memory**. That beats sorting, O(n log n), when k is small, and it works on a stream, where you can't
keep everything. It's worth comparing it with the other two "top k" tools you know: quickselect (lesson 15.3) is O(n) expected but needs all
the values at once and rearranges them, and bucketing by count (lesson 5.2) is O(n) but only works when the key is a count.

For the k *smallest*, flip everything: a *max*-heap of size k (negate the values in Python), whose top is the largest survivor.

## Pattern 2: merging k sorted lists

You have k sorted lists and want one sorted list. The smallest item still waiting anywhere is at the front of one of the lists. So keep
the k fronts in a heap. Pop the smallest, add it to the output, and push the next item from the *same* list.

```python
--8<-- "dsa/u19_heaps.py:merge-k"
```

Each tuple carries the list number and position, which say where the next item comes from, and the list number also serves as a
tiebreak when two values are equal. With N items in total, each is pushed and popped once in a heap of at most k items, so the cost is
**O(N log k)**. Merging the lists two at a time instead would cost O(N·k) if done one after another, or O(N log k) if done in pairs like
merge sort, which is another good answer.

## Pattern 3: two heaps for a running median

To keep the median of a growing collection, split the numbers into two halves. The *lower* half goes in a max-heap (negated, in Python)
and the *upper* half in a min-heap, with the lower half holding the same number of items or one more. Every value in the lower half is at
most every value in the upper half. Then the median is at the top of the lower heap, or the average of the two tops.

```python
--8<-- "dsa/u19_heaps.py:median"
```

The `add` method keeps the halves in order with a neat trick. Each new number goes into the lower half first, and then the lower half's
largest moves to the upper half. Whatever the new number was, the right value ends up crossing over, so every lower value stays at most every
upper value. Finally, if the upper half became bigger, its smallest moves back down. That's **O(log n) per add and O(1) per median**. The tests
compare it with `statistics.median` after each of 2,000 random insertions.

## Pattern 4: always run the most urgent thing next

A heap is the natural tool for simulations where, at each step, you take whichever item is most urgent: the earliest event, the task with the
most work left, the cheapest route found so far. Items can be pushed back with a new priority. Task Scheduler below is this pattern, and
Dijkstra's shortest-path algorithm (lesson 24.1) is its most important use.

## Spotting it in a problem

"**k largest**", "**k smallest**", "**k closest**", "**k most frequent**": pattern 1. "**Merge k sorted**" lists, arrays or streams, or "the k-th
smallest" in something made of sorted rows: pattern 2. "**Median**" of a stream, or anything that needs the two middle values while numbers keep
arriving: pattern 3. Repeatedly picking the **cheapest**, **earliest** or **most urgent** item while new ones arrive: pattern 4.

## Worked problems

### LeetCode 973 · K Closest Points to Origin (Medium), the heap way

Lesson 15.3 solved this with quickselect. Here is pattern 1. We want the k *smallest* distances, so we keep a *max*-heap of the k closest points
seen so far, storing negated squared distances, so that the farthest of the survivors is on top, ready to be dropped when a closer point arrives.

```python
--8<-- "dsa/worked/l19_2.py:lc973"
```

The point's position `i` goes into the tuple both to recover the point at the end and to break ties between equal distances. This is O(n log k),
against O(n) expected for quickselect, but it never has a bad case and it works when the points arrive one at a time. The tests check that the
answer contains k input points and that no point left out is closer than one included.

### LeetCode 23 · Merge k Sorted Lists (Hard)

You get k sorted linked lists. Merge them into one sorted linked list.

This is pattern 2 on linked lists. The heap holds the current front node of each list, keyed by its value. Pop the smallest node, attach it to
the end of the result, and push its successor, if it has one. A dummy node, as in lesson 11.1, avoids a special case for the first node.

```python
--8<-- "dsa/worked/l19_2.py:lc23"
```

The tuple's middle element, the list number `i`, matters more here than it looks. Two nodes with the same value would otherwise be compared with
each other, and `ListNode` objects can't be compared, so Python would raise an error. With `i` in the middle, ties are always settled before the
comparison reaches the nodes. The cost is O(N log k) for N nodes in total, and the result reuses the original nodes, so no new nodes are made. The
tests compare it with sorting all the values, including empty lists and an empty list of lists.

### LeetCode 378 · Kth Smallest Element in a Sorted Matrix (Medium)

In an n × n matrix, every row and every column is sorted in increasing order. Return the k-th smallest value overall.

Each row is a sorted list, so this is pattern 2: merge the rows with a heap, but stop after k items instead of merging everything. Put each row's
first value in a heap, pop k − 1 times (each time pushing the next value from the same row), and the k-th smallest is then at the top. We can
start with at most the first k rows: their first values are no larger than anything in a later row, because the columns are sorted, so the first
k rows already hold k values that are at most anything further down.

```python
--8<-- "dsa/worked/l19_2.py:lc378"
```

The heap holds at most min(n, k) items and we pop k − 1 times, so the cost is O(k log min(n, k)). A cleverer method binary searches on the *answer*
(lesson 12.3): for a candidate value, count how many matrix entries are at most it by walking from the bottom-left corner, in O(n). That gives
O(n log(range of values)), which is better when k is large, and it's the method in the most popular published solutions. The tests compare with
sorting all the values.

### LeetCode 621 · Task Scheduler (Medium)

The CPU must run a list of tasks, each a letter. Each takes one interval. Between two runs of the *same* letter there must be at least n intervals,
which can be filled with other tasks or left idle. What's the fewest intervals needed to finish everything?

The greedy idea is to always run the available task with the most copies left, because those are the ones that will otherwise cause idle time at
the end. That's pattern 4. Keep a max-heap of remaining counts for the tasks that are ready to run, and a queue of tasks that are cooling down, each
with the time it becomes ready again. At each interval, run the top task from the heap (if any), put it into the cooling queue if it has copies
left, and move any task whose cooling has finished back into the heap.

```python
--8<-- "dsa/worked/l19_2.py:lc621"
```

With 26 letters the heap is tiny, so each interval costs O(1) in practice, and the number of intervals is at most the answer. There's also a beautiful
formula: if the most common letter appears `most` times, and `ties` letters share that count, the answer is the larger of the number of tasks and
`(most − 1) × (n + 1) + ties`, because the most common letter forces `most − 1` full blocks of length n + 1 plus a final partial block. It's what the
tests compare the simulation with, and it's worth deriving once on paper, but the simulation is the pattern that carries over to harder scheduling
problems.

### LeetCode 295 · Find Median from Data Stream (Hard)

Design a `MedianFinder` with `addNum(num)` and `findMedian()`. This is exactly pattern 3, and our `MedianFinder` simply gives LeetCode's method names
to the `RunningMedian` class above. What to rehearse is the explanation: two heaps holding the lower and upper halves, the lower half allowed one
extra item, the "push into lower, move lower's largest up, rebalance" trick that keeps the halves in order, and the costs, O(log n) per add and O(1)
per median. The tests replay the problem's example and compare with sorting after every operation.

### LeetCode 1851 · Minimum Interval to Include Each Query (Hard)

For each query point q, return the size (right − left + 1) of the smallest interval that contains q, or −1 if none does.

Answering each query by scanning all intervals is O(n × q), too slow for 10⁵ of each. The trick is to answer the queries *offline*, in sorted order, not in the order
given. Sort the intervals by left end and walk through the queries from smallest to largest. Before answering q, push every interval that starts at or before q into a
min-heap keyed by size. Intervals at the top of the heap that ended before q can never help this query or any later one (the later ones are even larger), so pop them for
good. Then the top of the heap is the answer.

```python
--8<-- "dsa/worked/l19_2.py:lc1851"
```

Every interval is pushed and popped at most once, so it's O((n + q) log n) plus the two sorts. Answers are written to `answer[idx]`, the query's original position. The tests
compare it with checking every interval for every query.

## Mistakes people make

Using a max-heap of everything for "k largest" costs O(n) memory and O(n log n) time where a min-heap of size k does better. Pushing tuples whose
later elements can't be compared, like `(value, node)`, crashes on ties; put a counter or index in the middle. In the median pattern, forgetting to
negate when moving between the two heaps silently corrupts both halves. And in merging, pushing *all* items into the heap at the start works but makes
the heap size N instead of k.

## Practice

--8<-- "practice-19.2.md"

## Check yourself

??? question "Why does 'k largest' use a min-heap, not a max-heap?"
    The heap must quickly reveal which of the current top k to drop: the smallest one, which a min-heap keeps at the top.

??? question "In Merge k Sorted Lists, why is the list number put in the middle of each tuple?"
    So that two equal values are compared by list number and the comparison never reaches the nodes, which can't be compared.

??? question "In the running median, why does every new number go into the lower half first?"
    Moving the lower half's largest up afterwards makes sure the right value crosses over, whatever the new number was, so the halves stay in
    order with no special cases.

## Follow-ups interviewers ask

??? question "Find Median from Data Stream if all numbers are between 0 and 100?"
    Keep 101 counts and walk them to find the middle, O(100) per query and O(1) per insert, simpler than two heaps.

??? question "Task Scheduler without a heap?"
    There's a counting formula: (highest count − 1) × (n + 1) + (number of tasks with that highest count), or the total number of tasks if that's larger.

??? question "Merge k sorted lists by pairs instead of a heap?"
    Merging pairs round by round (like merge sort's levels) is also O(N log k) for N total nodes, and uses no heap.
<div class="done-box" data-lesson="19.2"></div>
