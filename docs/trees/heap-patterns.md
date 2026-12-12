# 19.2 Heap patterns

*Core · about 70 minutes · builds on [11.2](../core/linked-list-techniques.md), [15.3](../recursion/quicksort.md), [19.1](heaps.md)*

Lesson 19.1 showed what a heap is and how `heapq` works. This lesson is about where heaps are useful.

In interviews, heap problems almost always use one of a few patterns. When you know them, the hard part of a heap problem is usually only recognising which pattern
it is. We go through the patterns one at a time, each with its code and its cost. Then we work through problems that use them, including two of the classic Hard
problems.

## Pattern 1: top k with a heap of size k

To keep the k *largest* values from a long list or a stream, keep a *min*-heap of at most k values. Its top is the smallest of the current top k: the weakest survivor.

When a new value arrives:

1. Push it.
2. If the heap now holds k + 1 values, pop the smallest, because it cannot be in the top k.

```python
--8<-- "dsa/u19_heaps.py:top-k"
```

**Cost.** **O(n log k) time and O(k) memory.** That is better than sorting, O(n log n), when k is small. And it works on a stream, where you cannot keep everything.

Compare it with the other two "top k" tools that you know:

| Tool | Cost | Limitation |
| --- | --- | --- |
| heap of size k | O(n log k) | none; works on a stream |
| quickselect (lesson 15.3) | O(n) expected | needs all the values at once, and rearranges them |
| bucketing by count (lesson 5.2) | O(n) | only works when the key is a count |

For the k *smallest*, do the opposite: a *max*-heap of size k (negate the values in Python), whose top is the largest survivor.

## Pattern 2: merging k sorted lists

You have k sorted lists, and you want one sorted list. The smallest item that is still waiting is at the front of one of the lists. So:

1. Keep the k fronts in a heap.
2. Pop the smallest, and add it to the output.
3. Push the next item from the *same* list.

```python
--8<-- "dsa/u19_heaps.py:merge-k"
```

**What the tuple carries.** Each tuple carries the list number and the position, which say where the next item comes from. The list number is also a tiebreak when two values are
equal.

**Cost.** With N items in total, each is pushed and popped once, in a heap of at most k items. So the cost is **O(N log k)**.

Merging the lists two at a time instead costs:

- O(N·k), if done one after another;
- O(N log k), if done in pairs like merge sort. That is another good answer.

## Pattern 3: two heaps for a running median

To keep the median of a growing collection, split the numbers into two halves:

- the *lower* half goes in a max-heap (negated, in Python);
- the *upper* half goes in a min-heap;
- the lower half holds the same number of items, or one more.

Every value in the lower half is at most every value in the upper half. Then the median is at the top of the lower heap, or it is the average of the two tops.

```python
--8<-- "dsa/u19_heaps.py:median"
```

**The `add` method keeps the halves in order with a neat method:**

1. Each new number goes into the lower half first.
2. Then the lower half's largest value moves to the upper half. Whatever the new number was, the correct value crosses over. So every lower value stays at most every upper value.
3. Finally, if the upper half became bigger, its smallest value moves back down.

**Cost.** **O(log n) for each add, and O(1) for each median.**

The tests compare it with `statistics.median` after each of 2,000 random insertions.

## Pattern 4: always run the most urgent thing next

A heap is the natural tool for simulations where, at each step, you take whichever item is most urgent: the earliest event, the task with the most work left, the cheapest route
found so far. Items can be pushed back with a new priority.

Task Scheduler, below, is this pattern. Dijkstra's shortest-path algorithm (lesson 24.1) is its most important use.

## Spotting it in a problem

| Words in the problem | Pattern |
| --- | --- |
| "**k largest**", "**k smallest**", "**k closest**", "**k most frequent**" | 1 |
| "**merge k sorted**" lists, arrays or streams; "the k-th smallest" in something made of sorted rows | 2 |
| "**median**" of a stream; anything that needs the two middle values while numbers keep arriving | 3 |
| repeatedly choosing the **cheapest**, **earliest** or **most urgent** item while new ones arrive | 4 |

## Worked problems

### LeetCode 973 · K Closest Points to Origin (Medium), the heap way

Lesson 15.3 solved this with quickselect. Here is pattern 1.

We want the k *smallest* distances. So we keep a *max*-heap of the k closest points seen so far. We store negated squared distances, so that the farthest of the survivors is on
top, ready to be dropped when a closer point arrives.

```python
--8<-- "dsa/worked/l19_2.py:lc973"
```

**The point's position `i` goes into the tuple** for two reasons: to recover the point at the end, and to break ties between equal distances.

**Cost.** O(n log k), against O(n) expected for quickselect. But it never has a bad case, and it works when the points arrive one at a time.

The tests check that the answer contains k input points, and that no point left out is closer than one included.

### LeetCode 23 · Merge k Sorted Lists (Hard)

You get k sorted linked lists. Merge them into one sorted linked list.

This is pattern 2 on linked lists. The heap holds the current front node of each list, keyed by its value.

1. Pop the smallest node.
2. Attach it to the end of the result.
3. Push its successor, if it has one.

A dummy node, as in lesson 11.1, avoids a special case for the first node.

```python
--8<-- "dsa/worked/l19_2.py:lc23"
```

**The tuple's middle element, the list number `i`, is more important here than it looks.** Without it, two nodes with the same value would be compared with each other. `ListNode`
objects cannot be compared, so Python would raise an error. With `i` in the middle, ties are always settled before the comparison reaches the nodes.

**Cost.** O(N log k) for N nodes in total. The result uses the original nodes again, so no new nodes are made.

The tests compare it with sorting all the values, including empty lists and an empty list of lists.

### LeetCode 378 · Kth Smallest Element in a Sorted Matrix (Medium)

In an n × n matrix, every row and every column is sorted in increasing order. Return the k-th smallest value overall.

Each row is a sorted list. So this is pattern 2: merge the rows with a heap, but stop after k items instead of merging everything.

1. Put each row's first value in a heap.
2. Pop k − 1 times. Each time, push the next value from the same row.
3. The k-th smallest is then at the top.

**We can start with at most the first k rows.** Their first values are no larger than anything in a later row, because the columns are sorted. So the first k rows already hold k
values that are at most anything further down.

```python
--8<-- "dsa/worked/l19_2.py:lc378"
```

**Cost.** The heap holds at most min(n, k) items, and we pop k − 1 times. So the cost is O(k log min(n, k)).

**A more clever method binary searches on the *answer*** (lesson 12.3). For a candidate value, count how many matrix entries are at most that value by walking from the bottom-left
corner, in O(n). That gives O(n log(range of values)), which is better when k is large. It is the method in the most popular published solutions.

The tests compare with sorting all the values.

### LeetCode 621 · Task Scheduler (Medium)

The CPU must run a list of tasks. Each task is a letter, and each takes one interval. Between two runs of the *same* letter, there must be at least n intervals. Those can be filled
with other tasks, or left idle. What is the smallest number of intervals needed to finish everything?

**The greedy idea:** always run the available task with the most copies left. Those are the ones that will otherwise cause idle time at the end. That is pattern 4.

Keep two structures:

- a max-heap of remaining counts, for the tasks that are ready to run;
- a queue of tasks that are cooling down, each with the time when it becomes ready again.

At each interval:

1. Run the top task from the heap (if there is one).
2. If it has copies left, put it into the cooling queue.
3. Move any task whose cooling has finished back into the heap.

```python
--8<-- "dsa/worked/l19_2.py:lc621"
```

**Cost.** With 26 letters, the heap is tiny. So each interval costs O(1) in practice, and the number of intervals is at most the answer.

**There is also a beautiful formula.** Suppose that the most common letter appears `most` times, and `ties` letters share that count. Then the answer is the larger of:

- the number of tasks;
- `(most − 1) × (n + 1) + ties`.

That is because the most common letter forces `most − 1` full blocks of length n + 1, plus a final partial block. The tests compare the simulation with this formula. It is worth
deriving once on paper. But the simulation is the pattern that carries over to harder scheduling problems.

### LeetCode 295 · Find Median from Data Stream (Hard)

Design a `MedianFinder` with `addNum(num)` and `findMedian()`.

This is exactly pattern 3. Our `MedianFinder` simply gives LeetCode's method names to the `RunningMedian` class above.

What to practise is the explanation:

- two heaps hold the lower and upper halves;
- the lower half is allowed one extra item;
- the "push into lower, move lower's largest up, rebalance" method keeps the halves in order;
- the costs: O(log n) for each add, and O(1) for each median.

The tests replay the problem's example, and compare with sorting after every operation.

### LeetCode 1851 · Minimum Interval to Include Each Query (Hard)

For each query point q, return the size (right − left + 1) of the smallest interval that contains q, or −1 if none does.

Answering each query by scanning all intervals is O(n × q). That is too slow for 10⁵ of each.

**The trick is to answer the queries *offline*:** in sorted order, not in the order given.

1. Sort the intervals by left end.
2. Walk through the queries from smallest to largest.
3. Before answering q, push every interval that starts at or before q into a min-heap keyed by size.
4. Intervals at the top of the heap that ended before q can never help this query, or any later one (the later ones are even larger). So pop them permanently.
5. Then the top of the heap is the answer.

```python
--8<-- "dsa/worked/l19_2.py:lc1851"
```

**Cost.** Every interval is pushed and popped at most once. So it is O((n + q) log n), plus the two sorts.

Answers are written to `answer[idx]`, the query's original position.

The tests compare it with checking every interval for every query.

## Mistakes people make

1. **Using a max-heap of everything for "k largest".** It costs O(n) memory and O(n log n) time, where a min-heap of size k does better.
2. **Pushing tuples whose later elements cannot be compared,** like `(value, node)`. It crashes on ties. Put a counter or index in the middle.
3. **In the median pattern, forgetting to negate when moving between the two heaps.** It corrupts both halves without any warning.
4. **In merging, pushing *all* items into the heap at the start.** It works, but it makes the heap size N instead of k.

## Practice

--8<-- "practice-19.2.md"

## Check yourself

??? question "Why does 'k largest' use a min-heap, not a max-heap?"
    The heap must quickly show which of the current top k to drop: the smallest one. A min-heap keeps that one at the top.

??? question "In Merge k Sorted Lists, why is the list number put in the middle of each tuple?"
    So that two equal values are compared by list number, and the comparison never reaches the nodes, which cannot be compared.

??? question "In the running median, why does every new number go into the lower half first?"
    Moving the lower half's largest value up afterwards makes sure that the correct value crosses over, whatever the new number was. So the halves stay in order, with no
    special cases.

## Follow-ups interviewers ask

??? question "Find Median from Data Stream if all numbers are between 0 and 100?"
    Keep 101 counts, and walk them to find the middle: O(100) for each query, and O(1) for each insert. That is simpler than two heaps.

??? question "Task Scheduler without a heap?"
    There is a counting formula: (highest count − 1) × (n + 1) + (number of tasks with that highest count), or the total number of tasks if that is larger.

??? question "Merge k sorted lists by pairs instead of a heap?"
    Merging pairs round by round (like merge sort's levels) is also O(N log k) for N total nodes, and it uses no heap.
<div class="done-box" data-lesson="19.2"></div>
