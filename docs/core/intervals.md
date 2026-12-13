# 13.2 Intervals

*Core · about 60 minutes · builds on [8.3](difference-arrays.md), [13.1](sorting-as-a-tool.md)*

Calendars, bookings, work shifts, the time that a car spends on a stretch of road: a lot of real data comes as *ranges*, with a start and an end. We call such a
range an *interval*. Interval problems ask the natural questions about them:

- Which intervals overlap?
- What does the calendar look like when overlapping meetings are combined?
- How many things are happening at the busiest moment?
- Where do two people's free times match?

Nearly all of these questions start with the same step: **sort the intervals by their start**. In that order, overlapping intervals end up next to each other,
and a single walk answers the question.

The rest of the lesson is about two things:

- doing that walk carefully;
- one more idea, the *sweep line*, which answers "how many at once?" questions.

## First, be exact about overlap

Two closed intervals `[a, b]` and `[c, d]` overlap when **a ≤ d and c ≤ b**. In words: each one starts before the other ends.

Memorise that form. The alternatives that people invent on the spot ("a is between c and d, or c is between a and b, or…") are longer and easier to get wrong.

**Decide about shared endpoints before you write any code.** Do `[1, 2]` and `[2, 3]` overlap?

- For closed intervals, yes: they share the point 2.
- For meetings where one ends at 2 and the next starts at 2, usually no: the room is free again.

Different problems choose differently. So read the statement and decide explicitly. In this lesson's merge, touching intervals count as overlapping.

## The idea: sort by start, then sweep once

Take the meetings `[1, 3], [2, 6], [8, 10], [15, 18]`. Combine the ones that overlap. The answer is `[1, 6], [8, 10], [15, 18]`.

Comparing every pair is O(n²). And it is not even enough by itself, because merges can chain: A overlaps B, and B overlaps C, even when A and C do not touch.

**Sort by start.** Then walk through the intervals, and keep a list of merged intervals.

**The key fact:** each new interval can only overlap the *last* merged interval. Here is why:

- Every earlier merged interval ended before the last one began.
- The last one began no later than the new interval.
- So the earlier ones are out of reach.

So for each new interval, there are only two cases:

- **It starts no later than the end of the last merged interval:** it overlaps. Extend the last merged interval.
- **Otherwise:** it starts a new merged interval.

<div class="stepper" data-trace="merge-intervals"></div>

```python
--8<-- "dsa/u13_intervals.py:merge"
```

**The `max` in the extension is easy to forget.** If `[1, 10]` is followed by `[2, 3]`, the merged interval must stay `[1, 10]`. Setting its end to 3 would make it
smaller.

**Cost.** Sorting costs O(n log n) and the walk O(n). So the total is **O(n log n)**.

The tests check, on 2,000 random sets, that the result covers exactly the same points as the input, and that the output intervals do not overlap.

## The kinds of interval problems

### Merging and inserting

Merging is the code above.

Inserting one new interval into a list that is already sorted and merged needs no sort. Three phases do it:

1. Copy the intervals that end before the new one starts.
2. Absorb every interval that overlaps it into one bigger interval.
3. Copy the rest.

That is O(n).

```python
--8<-- "dsa/u13_intervals.py:insert"
```

### Intersecting two lists

Sometimes there are two sorted lists of intervals, such as two people's free times. Their overlaps come from walking both lists together, with one pointer each. That is the
same-direction two pointers of lesson 6.2. The worked problem Interval List Intersections, below, shows how to decide which pointer moves.

### Counting how many overlap at once: the sweep line

"What is the smallest number of meeting rooms needed?" really asks "what is the largest number of meetings in progress at the same moment?".

1. Change each meeting into two *events*: +1 at its start, and −1 at its end.
2. Sort the events by time.
3. Keep a running total. The largest total is the answer.

It is like sliding a vertical line along a timeline and counting how many meetings it crosses. That is why it is called a *sweep line*.

```python
--8<-- "dsa/u13_intervals.py:rooms"
```

**Ties decide correctness.** Here, a meeting that ends at time t frees its room for one that starts at t. So at equal times, the ends must be counted before the starts.
Sorting `(time, change)` tuples does that automatically, because −1 sorts before +1.

If the problem said that intervals that share an endpoint *do* clash, you would need one of these:

- starts before ends at equal times;
- for whole-number times, the end event moved to `end + 1`. The worked problem 2406 below does that.

The sweep line is the difference array of lesson 8.3 with the empty positions skipped. It works even when times are huge or have fractions, because it only looks at the times
where something changes. A heap-based solution also exists, and lesson 19.2 shows it.

### Choosing intervals

"Remove the fewest intervals so that the rest do not overlap" and "shoot the fewest arrows to burst all balloons" are about *choosing* intervals. A greedy choice solves them:
sort by *end*, and always keep the interval that finishes first. The argument for why that is correct belongs to lesson 26.1.

## Spotting it in a problem

**The inputs tell you:** pairs of numbers that are **ranges**, such as meetings, bookings, time slots or segments on a line.

**The question words are** "**merge**", "**overlap**", "**free time**", "**intersection**", "**minimum rooms**", "**platforms**", "**groups**" or "**arrows**".

**Before coding, decide two things:**

- whether the intervals are closed or half-open;
- what happens at a shared endpoint.

## Worked problems

### LeetCode 56 · Merge Intervals (Medium)

Given a list of intervals, merge all the overlapping ones and return the result.

This is the lesson's main code, so the thing to practise is the explanation:

1. Sort by start.
2. Each interval can only overlap the last merged interval, because every earlier merged interval ended before the last one began.
3. So one pass either extends the last merged interval (with `max`, because the new interval might be inside it), or starts a new one.

**Cost.** O(n log n) for the sort, and O(n) for the pass.

In an interview, also say that touching intervals like `[1,4]` and `[4,5]` merge here. The problem's second example shows exactly that.

### LeetCode 57 · Insert Interval (Medium)

Given a list of intervals that are already sorted and do not overlap, insert `newInterval`, and merge where necessary.

You could add it and run Merge Intervals again, for O(n log n). But the input is already sorted, so a single O(n) pass does it. The pass has three phases, and saying them
aloud is half the solution:

1. Copy the intervals that end before the new one starts.
2. Absorb every interval that overlaps the new one, by taking the smaller start and the larger end.
3. Copy everything after.

The function shown earlier does exactly that. The tests compare it with merging the whole list from the beginning.

### LeetCode 986 · Interval List Intersections (Medium)

You get two lists of closed intervals, `firstList` and `secondList`. Each list is sorted, and its intervals do not overlap each other. Return the intersection of the two
lists: every stretch that is covered by an interval from both.

**The intersection of two intervals is easy.** It runs from the later start to the earlier end. It is empty if that range is empty.

**The question is how to avoid comparing every pair.** Walk both lists, with one pointer each:

1. Look at the current interval from each list, and record their intersection, if there is one.
2. Move past the interval that *ends first*.

**Why that interval can go:** it cannot meet anything else in the other list. The other list's next interval starts after that list's current interval ends, which is after
this one ends.

The interval that ends later might still overlap the next interval from the first list's side, so it stays.

```python
--8<-- "dsa/worked/l13_2.py:lc986"
```

**Cost.** Each step moves one pointer, so the time is O(n + m), with O(1) extra memory apart from the answer.

The tests compare it with intersecting every pair of intervals, on random sorted lists.

### LeetCode 2406 · Divide Intervals Into Minimum Number of Groups (Medium)

Divide the closed intervals into the smallest number of groups, so that no two intervals in the same group intersect. Here, `[1, 5]` and `[5, 8]` *do* intersect, because they
share the point 5. Return the number of groups.

**A lower limit.** Take the largest number of intervals that share a single point. They all need different groups. So you cannot do with fewer groups than that.

**It is also enough.**

1. Walk the intervals in order of start.
2. Put each one into any group whose last interval has already ended.
3. A new group is only necessary when every existing group is busy at that moment. That means that many intervals overlap there.

So the answer is "the largest number of intervals that cover one point". That is a sweep line.

**The only care is the tie rule.** Intervals that share an endpoint clash. So an interval `[left, right]` is still busy at `right`, and only frees its group at `right + 1`.
Recording its end event at `right + 1` makes the ordinary sort (ends before starts at equal times) give the correct answer.

```python
--8<-- "dsa/worked/l13_2.py:lc2406"
```

**Cost.** There are 2n events. So sorting costs O(n log n), and the sweep O(n).

The other common solution sorts the intervals by start, and keeps a heap of group end times (lesson 19.2). That is also O(n log n).

The tests compare this function with counting, for every point, how many intervals cover it.

## Mistakes people make

1. **Not sorting first.** It misses overlaps between intervals that are not neighbours in the input.
2. **Writing `merged[-1][1] = end` instead of using `max`.** It makes an interval smaller when it contains the next one.
3. **Getting the tie rule wrong at equal times.** You are off by one room or one group. So decide whether touching intervals clash before you write anything.
4. **Changing the input by accident.** This is easy here. `sorted` copies the outer list, but the inner interval lists are shared (lesson 1.1). So changing `merged[-1][1]`
   can change the caller's data, unless you copy each interval as you add it.

## Practice

--8<-- "practice-13.2.md"

## Check yourself

??? question "Why does each new interval only need to be compared with the last merged interval?"
    Intervals are handled in order of start. Every earlier merged interval ended before the last merged one started, and that is no later than the new interval's
    start. So they cannot overlap the new interval.

??? question "Meetings [1, 4], [4, 6], [2, 5]: how many rooms if a meeting ending at 4 frees a room for one starting at 4?"
    2. The events in order are 1 +1, 2 +1, 4 −1, 4 +1, 5 −1, 6 −1, and the running total is never more than 2.

??? question "In Interval List Intersections, why do we move past the interval that ends first?"
    The other list's next interval starts after that list's current interval ends, which is after this one ends. So the interval that ends first cannot meet anything
    else.

## Follow-ups interviewers ask

??? question "Insert Interval if the input list were very long and you inserted many times?"
    Keep the intervals in a balanced sorted structure (a sorted list or a tree). Then finding the overlapping ones is O(log n) plus the number merged, instead of
    rebuilding the list each time.

??? question "How many meeting rooms are needed, without a heap?"
    Sort all starts and all ends separately, and sweep with two pointers. A start before the next end needs a new room; otherwise, a room becomes free. The largest
    count is the answer.

??? question "Do intervals that touch (one ends at 5, the next starts at 5) overlap?"
    It depends on the problem, so ask. Merge Intervals treats them as overlapping; meeting rooms usually do not. The answer changes a < into a ≤.
<div class="done-box" data-lesson="13.2"></div>
