# 32.2 Segment trees with lazy propagation

*Extended · about 70 minutes · builds on [8.3](../core/difference-arrays.md), [32.1](range-queries.md)*

Lesson 32.1's segment tree updates one position at a time. Some problems instead say "add 1 to every moment from 10 to 20", or "set every
cell under this square to height 7", and then ask about a range. Updating each position separately would cost O(n) per update. A difference
array (lesson 8.3) handles range additions in O(1), but only if you ask your questions at the end, not in between.

*Lazy propagation* lets a segment tree do both in O(log n): change a whole range, then ask about a range, then change another, in any order. The
idea is a very human kind of laziness. When an update covers a node's whole range, you change the node's summary and leave a note saying "my
children still need this change". You only pass the note down if someone later needs one of the children.

## The idea: write a note instead of doing the work

Picture the segment tree from lesson 32.1. The root covers positions 0 to 15, its children cover 0 to 7 and 8 to 15, and so on. Suppose the update
is "add 3 to positions 0 to 7". The node for 0 to 7 is entirely inside that range. Its maximum simply goes up by 3, whatever the values underneath
are. So you do that, write "+3 still owed to my children" on the node, and stop. You never touch the eight leaves.

Later, a query asks for the maximum over positions 2 to 5. To answer it you have to go below the 0-to-7 node. Before you step down, you *push* its
note: each child gets +3 added to its maximum and to its own note, and the parent's note is cleared. Now the children are correct, and you continue.

Each update or query touches O(log n) nodes, as in lesson 32.1, and pushes at most one note at each, so both stay **O(log n)**.

## Two kinds of notes, and combining them

The note says what change is still owed. Two kinds are common:

- **add v**: every value in the range goes up by v. Two adds combine by adding: +3 then +2 is +5.
- **set v**: every value in the range becomes v. A set wipes out any older note: whatever was owed before, the values are now v.

If a tree supports both, the note is "set to s (maybe), then add a", and the rules are: a new set replaces the whole note with "set to s, add 0"; a new
add increases a. When pushing, apply the set first, then the add. The summaries follow the same rules: a set makes the maximum and minimum equal s; an
add shifts both by a.

## A tree that grows as needed

Some problems have positions up to 10⁹, far too many for a list. Two fixes exist. One is coordinate compression (lesson 32.1 used it for Fenwick trees): collect
all the positions that appear in the input, sort them, and number them. That needs all the updates in advance. The other, which works even for
online designs like My Calendar III, is to create nodes only when they're first needed. A node with no children holds the same value at every
position in its range, so a query that reaches it can answer straight away.

Here's a complete tree with set, add, maximum and minimum, built that way:

```python
--8<-- "dsa/worked/l32_2.py:lazy-tree"
```

Each update or query splits at most a few nodes on each level of the tree, and there are only about 30 levels for a range of 10⁹, so each call creates at most
a small, fixed number of nodes (in the low hundreds). With 10⁴ operations that's at most a couple of million nodes, and usually far fewer.

## The kinds of lazy segment-tree problems

**Range add, range max.** Bookings, overlapping intervals over time, "how busy is the busiest moment". My Calendar III below.

**Range set, range max.** Stacking: something lands on a range and flattens it to a new height. Falling Squares below.

**Range set, range check.** Mark ranges on or off and ask "is all of this range on?" (the minimum is 1). Range Module below.

**Range add, range sum.** The sum of a node changes by (value × length of the range). Same structure, different summary.

## Spotting it in a problem

Look for **updates that cover a range** (add to all, set all, cover from L to R) **mixed with questions about ranges**, with many of each. If all updates
come before all questions, a difference array or a sweep is simpler. If updates touch single positions, lesson 32.1's tree is enough.

## Worked problems

### LeetCode 732 · My Calendar III (Hard)

Each call `book(start, end)` adds an event on the half-open interval [start, end). After each booking, return the largest number of events that overlap
at any single moment. Times go up to 10⁹, with up to 400 calls.

Each booking adds 1 to every moment from start to end − 1, and the answer is the maximum over all moments. That's range add plus a maximum, and the root's
summary already holds the maximum over everything.

```python
--8<-- "dsa/worked/l32_2.py:lc732"
```

O(log 10⁹) ≈ 30 levels per booking. With only 400 calls, a simpler solution also works: a sorted map of +1 at each start and −1 at each end, and a sweep
over it after each booking (O(n) per call). Mention it; the tree is what scales. The tests replay the statement's example and compare with counting overlaps
directly on random bookings.

### LeetCode 699 · Falling Squares (Hard)

Squares fall one at a time onto a line. Square i has its left edge at `left` and side length `side`. It falls straight down and stops on top of the highest
square beneath it (brushing the side of another square doesn't count as landing on it). After each square, report the height of the tallest stack so far.

A square covering positions left to left + side − 1 lands on the highest point in that range, so its top is (range max) + side. After it lands, every position
under it is exactly that top, which is a range *set*. Treat positions as cells: a square covering [left, left + side) occupies cells left to left + side − 1, and
two squares that only share an edge don't share a cell.

```python
--8<-- "dsa/worked/l32_2.py:lc699"
```

O(log range) per square. The tests replay the statement's two examples and compare with a dictionary of cell heights on small random inputs.

### LeetCode 715 · Range Module (Hard)

Design a structure that tracks half-open ranges of numbers, with `addRange(left, right)`, `removeRange(left, right)` and `queryRange(left, right)`, which asks
whether every number in [left, right) is currently tracked.

Store 1 for tracked and 0 for not tracked. Adding and removing are range sets; the query asks whether the minimum over the range is 1.

```python
--8<-- "dsa/worked/l32_2.py:lc715"
```

O(log range) per call. The other classic answer keeps a sorted list of disjoint intervals and merges or splits them with `bisect`, which is closer to lesson 13.2
and is a good alternative to mention. The tests replay the statement's example and compare with a plain Python set of numbers on small random ranges.

## Mistakes people make

**Forgetting to push before going down.** If a node has a pending note and you recurse into its children without pushing it, the children are stale, and both
updates and queries go wrong.

**Forgetting to pull after coming back up.** After updating the children, recompute the node's summary from them.

**Combining notes in the wrong order.** A set followed by an add is "set, then add". An add followed by a set is just the set. Getting this wrong is the most common
bug when a tree supports both.

**Inclusive versus half-open ranges.** LeetCode's [start, end) means positions start to end − 1. Convert once, at the edge of the problem, as the solutions above do.

**Using a list of size 4 × 10⁹.** Positions up to 10⁹ need compression or nodes created on demand.

## Practice

--8<-- "practice-32.2.md"

## Check yourself

??? question "A node covers 0 to 7 and holds 'add 3'. A query needs positions 2 to 5. What happens at that node?"
    The note is pushed: each child's maximum (and minimum) goes up by 3 and each child's own note gains +3; the node's note is cleared. Then the query
    goes down into the children.

??? question "A node holds 'set to 5, then add 2'. A new update says 'add 4'. What's the note now? And if the new update were 'set to 1'?"
    'Set to 5, then add 6'. If the update were 'set to 1', the note becomes 'set to 1, add 0'.

??? question "Why can a node without children answer any query about its range directly?"
    Its children were never created, so no update ever split its range: every position in it has received exactly the same changes and holds the same value.

## Follow-ups interviewers ask

??? question "How would you support range sum with range add?"
    Store the sum at each node. Adding v to a node covering k positions adds v × k to its sum; the note still just records v.

??? question "All the updates are known in advance. Does that change anything?"
    You can compress the coordinates and use a list-based tree, which is faster in practice. For My Calendar III you could also sweep sorted events.

??? question "Your recursive tree hits Python's recursion limit. What do you do?"
    It shouldn't: the depth is only about log₂ of the range, around 30 for 10⁹. If you see deep recursion, a range is probably not being split correctly.

<div class="done-box" data-lesson="32.2"></div>
