# 13.2 Intervals

*Core · about 60 minutes · builds on [8.3](difference-arrays.md), [13.1](sorting-as-a-tool.md)*

Calendars, bookings, shifts, the time a car spends on a stretch of road: a lot of real data comes as *ranges* with a
start and an end. Interval problems ask the natural questions about them. Which ranges overlap? What does the calendar
look like once overlapping meetings are combined? How many things are happening at the busiest moment? Where do two
people's free times line up?

Nearly all of these questions share one first step: sort the intervals by their start. Once the intervals are in that
order, overlapping ones end up next to each other and a single walk answers the question. The rest of the lesson is
about doing that walk carefully, and about one more idea, the sweep line, which handles "how many at once?" questions.

## First, be exact about overlap

Two closed intervals `[a, b]` and `[c, d]` overlap when a ≤ d and c ≤ b. In words: each one starts before the other ends.
It's worth memorising that form, because the alternatives people invent on the spot ("a is between c and d, or c is
between a and b, or…") are longer and easier to get wrong.

The other thing to settle before writing any code is what happens at a shared endpoint. Do `[1, 2]` and `[2, 3]` overlap?
For closed intervals, yes, they share the point 2. For meetings where one ends at 2 and the next starts at 2, usually no:
the room is free again. Different problems choose differently, so read the statement and decide explicitly. In this
lesson's merge, touching intervals count as overlapping.

## The idea: sort by start, then sweep once

Take the meetings `[1, 3], [2, 6], [8, 10], [15, 18]`. Combine the ones that overlap: the answer is
`[1, 6], [8, 10], [15, 18]`. Comparing every pair is O(n²), and it isn't even enough by itself, because merges can chain:
A overlaps B and B overlaps C even when A and C don't touch.

Sort by start. Now walk through the intervals, keeping a list of merged intervals. The key fact is that each new interval
can only overlap the *last* merged interval. Every earlier merged interval ended before the last one began, and the last
one began no later than the new interval, so the earlier ones are out of reach. So for each new interval there are only
two cases. If it starts no later than the last merged interval ends, it overlaps, and we extend the last merged interval.
Otherwise it starts a new merged interval.

<div class="stepper" data-trace="merge-intervals"></div>

```python
--8<-- "dsa/u13_intervals.py:merge"
```

The `max` in the extension is easy to forget. If `[1, 10]` is followed by `[2, 3]`, the merged interval must stay
`[1, 10]`; setting its end to 3 would shrink it. Sorting costs O(n log n) and the walk O(n), so the total is
**O(n log n)**. The tests check, on 2,000 random sets, that the result covers exactly the same points as the input and
that the output intervals don't overlap.

## The kinds of interval problems

### Merging and inserting

Merging is the code above. Inserting one new interval into a list that is already sorted and merged needs no sort: copy
the intervals that end before the new one starts, absorb every interval that overlaps it into one bigger interval, then
copy the rest. That's O(n).

```python
--8<-- "dsa/u13_intervals.py:insert"
```

### Intersecting two lists

When there are two sorted lists of intervals, such as two people's free times, their overlaps come from walking both
lists together with one pointer each, the same-direction two pointers of lesson 6.2. The worked problem Interval List
Intersections below shows how to decide which pointer moves.

### Counting how many overlap at once: the sweep line

"What's the fewest meeting rooms needed?" really asks "what's the largest number of meetings in progress at the same
moment?". Turn each meeting into two *events*: +1 at its start and −1 at its end. Sort the events by time and keep a running
total. It's like sliding a vertical line along a timeline and counting how many meetings it crosses, which is why it's
called a *sweep line*.

```python
--8<-- "dsa/u13_intervals.py:rooms"
```

Ties decide correctness. Here a meeting ending at time t frees its room for one starting at t, so at equal times the ends
must be counted before the starts. Sorting `(time, change)` tuples does that automatically, because −1 sorts before +1. If
the problem said that intervals sharing an endpoint *do* clash, starts would have to come first, or, for whole-number
times, the end event could be moved to `end + 1`, which is what the worked problem 2406 below does.

The sweep line is the difference array of lesson 8.3 with the empty positions skipped. It works even when times are huge
or have fractions, because it only looks at the times where something changes. A heap-based solution also exists and is
shown in lesson 19.2.

### Choosing intervals

"Remove the fewest intervals so the rest don't overlap" or "shoot the fewest arrows to burst all balloons" are about
*choosing* intervals. They're solved by a greedy choice (sort by *end* and always keep the interval that finishes first),
and the argument for why that's right belongs to lesson 26.1.

## Spotting it in a problem

The inputs give it away: pairs of numbers that are **ranges**, such as meetings, bookings, time slots or segments on a line.
The question words are "**merge**", "**overlap**", "**free time**", "**intersection**", "**minimum rooms**",
"**platforms**", "**groups**" or "**arrows**". Before coding, settle two things: whether the intervals are closed or
half-open, and what happens at a shared endpoint.

## Worked problems

### LeetCode 56 · Merge Intervals (Medium)

Given a list of intervals, merge all the overlapping ones and return the result. This is the lesson's main code, so the
thing to practise is the explanation. Sort by start. Then each interval can only overlap the last merged interval, because
every earlier merged interval ended before the last one began. So one pass either extends the last merged interval (with
`max`, because the new interval might be inside it) or starts a new one. O(n log n) for the sort and O(n) for the pass. In
an interview, also say that touching intervals like `[1,4]` and `[4,5]` merge here, because the problem's second example
shows exactly that.

### LeetCode 57 · Insert Interval (Medium)

Given a list of intervals that are already sorted and don't overlap, insert `newInterval` and merge where needed. You
could add it and run Merge Intervals again for O(n log n), but the input is already sorted, so a single O(n) pass does it.
The pass has three phases, and saying them aloud is half the solution: copy the intervals that end before the new one
starts; absorb every interval that overlaps the new one by taking the smaller start and the larger end; copy everything
after. The function shown earlier does exactly that. The tests compare it with merging the whole list from scratch.

### LeetCode 986 · Interval List Intersections (Medium)

You get two lists of closed intervals, `firstList` and `secondList`. Each list is sorted and its intervals don't overlap
each other. Return the intersection of the two lists: every stretch covered by an interval from both.

The intersection of two intervals is easy: it runs from the later start to the earlier end, and it's empty if that range
is empty. The question is how to avoid comparing every pair. Walk both lists with one pointer each. At each step, look at
the current interval from each list and record their intersection, if any. Then move past the interval that *ends first*.
That interval can't meet anything else in the other list, because the other list's next interval starts after the
current one ends, which is after this one ends. The interval that ends later might still overlap the next interval from
the first list, so it stays.

```python
--8<-- "dsa/worked/l13_2.py:lc986"
```

Each step moves one pointer, so the time is O(n + m), with O(1) extra memory apart from the answer. The tests compare it
with intersecting every pair of intervals, on random sorted lists.

### LeetCode 2406 · Divide Intervals Into Minimum Number of Groups (Medium)

Divide the closed intervals into the fewest groups so that no two intervals in the same group intersect. Here,
`[1, 5]` and `[5, 8]` *do* intersect, because they share the point 5. Return the number of groups.

The fewest groups you could hope for is the largest number of intervals that share a single point, since those all need
different groups. It's also enough: walk the intervals in order of start and put each into any group whose last interval
has already ended; a new group is only needed when every existing group is busy at that moment, which means that many
intervals overlap there. So the answer is "the largest number of intervals covering one point", and that's a sweep line.

The only care is the tie rule. Intervals sharing an endpoint clash, so an interval `[left, right]` is still busy at `right`
and only frees its group at `right + 1`. Recording its end event at `right + 1` makes the ordinary sort (ends before starts
at equal times) give the right answer.

```python
--8<-- "dsa/worked/l13_2.py:lc2406"
```

There are 2n events, so sorting costs O(n log n) and the sweep O(n). The other common solution sorts the intervals by start
and keeps a heap of group end times (lesson 19.2), which is also O(n log n). The tests compare this function with counting,
for every point, how many intervals cover it.

## Mistakes people make

Not sorting first misses overlaps between intervals that aren't neighbours in the input. Writing `merged[-1][1] = end`
instead of using `max` shrinks an interval that contains the next one. Getting the tie rule wrong at equal times is off by
one room or one group, so decide whether touching intervals clash before writing anything. And mutating the input by
accident is easy here: `sorted` copies the outer list, but the inner interval lists are shared (lesson 1.1), so changing
`merged[-1][1]` can change the caller's data unless you copy each interval as you add it.

## Practice

--8<-- "practice-13.2.md"

## Check yourself

??? question "Why does each new interval only need to be compared with the last merged interval?"
    Intervals are handled in order of start. Every earlier merged interval ended before the last merged one started,
    which is no later than the new interval's start, so they can't overlap the new interval.

??? question "Meetings [1, 4], [4, 6], [2, 5]: how many rooms if a meeting ending at 4 frees a room for one starting at 4?"
    2. The events in order are 1 +1, 2 +1, 4 −1, 4 +1, 5 −1, 6 −1, and the running total peaks at 2.

??? question "In Interval List Intersections, why do we move past the interval that ends first?"
    The other list's next interval starts after its current interval ends, which is after this one ends, so the
    interval that ends first can't meet anything else.

## Follow-ups interviewers ask

??? question "Insert Interval if the input list were very long and you inserted many times?"
    Keep the intervals in a balanced sorted structure (a sorted list or tree) so that finding the overlapping ones is O(log n) plus the number merged,
    instead of rebuilding the list each time.

??? question "How many meeting rooms are needed, without a heap?"
    Sort all starts and all ends separately and sweep with two pointers: a start before the next end needs a new room, otherwise a room frees up. The
    largest count is the answer.

??? question "Do intervals that touch (one ends at 5, the next starts at 5) overlap?"
    It depends on the problem, so ask. Merge Intervals treats them as overlapping; meeting rooms usually don't. The answer changes a < into a ≤.
<div class="done-box" data-lesson="13.2"></div>
