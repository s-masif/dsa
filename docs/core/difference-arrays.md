# 8.3 Difference arrays

*Core · about 40 minutes · builds on [8.1](prefix-sums.md)*

Prefix sums made *reading* a range cheap. This lesson does the opposite and makes *changing* a range cheap. Suppose
you start with a row of zeros and receive a long list of instructions, each saying "add 5 to every position from 10 to
1,000" or "add 2 to every position from 3 to 7". If you carry out each instruction with a loop, a single instruction
can cost O(n), and many of them can cost O(n × number of instructions). When you only need the final values at the end,
there's a much better way.

The trick is to stop thinking about values and think about *changes*. A range update doesn't change much: the values
go up by 5 where the range starts and come back down by 5 just after it ends. Record only those two changes, and work
out all the values in one pass at the end.

## The idea, on paper

Take a row of five zeros and the instruction "add 2 to positions 1 to 3". Instead of touching positions 1, 2 and 3, we
make two marks in a separate list called `diff`: +2 at position 1, where the increase starts, and −2 at position 4,
just after it ends.

```text
update: add 2 to positions 1..3            diff:   0 +2  0  0 -2
running total of diff:                              0  2  2  2  0
```

Now take the running total of `diff`, which is exactly a prefix sum from lesson 8.1. It's 0 until position 1, jumps to
2 at position 1, stays at 2, and drops back to 0 at position 4. That's the row we wanted. Two marks did the work of a
loop over the whole range.

What makes this really useful is that overlapping updates simply add their marks together. Apply "add 1 to positions
0 to 4" and "add 5 to positions 2 to 3" to five zeros, and `diff` becomes `[1, 0, 5, 0, −5, −1]`. Its running totals are
`[1, 1, 6, 6, 1]`, which is exactly what applying both updates by hand would give.

```pycon
>>> n, diff = 5, [0] * 6
>>> for left, right, amount in [(0, 4, 1), (2, 3, 5)]:
...     diff[left] += amount
...     diff[right + 1] -= amount
...
>>> diff
[1, 0, 5, 0, -5, -1]
>>> from itertools import accumulate
>>> list(accumulate(diff[:n]))
[1, 1, 6, 6, 1]
```

Here is the general version, which takes any number of updates and returns the final row:

```python
--8<-- "dsa/u08_prefix.py:difference"
```

`diff` has n + 1 slots, one more than the row, so that `right + 1` is always a valid position even when the range ends
at the last position. Each update is O(1), and the final pass is O(n), so the whole job is **O(n + number of
updates)** instead of O(n × number of updates).

### How this relates to prefix sums

Difference arrays and prefix sums undo each other. The prefix sum of a list of differences gives back the values, and
the differences between neighbouring values give back the list of differences. If you remember one of the two, you can
always rebuild the other. In mathematics the same pair is called differencing and summing, the discrete cousins of
differentiation and integration, which is a nice way to remember that they're opposites.

## The kinds of difference-array problems

### Many range updates, read at the end

This is the basic use: bookings, schedules, or "add v to every position in a range", with all the reading done after
all the updates. Corporate Flight Bookings below is the textbook example.

### How many intervals cover each point

If every interval adds 1 to the positions it covers, the final row tells you, for every point, how many intervals cover
it. That answers questions like "what's the largest number of meetings happening at once?" or "is there any moment
when the car holds more people than it has seats?" The worked problem Car Pooling is this kind. When the coordinates
are huge or not whole numbers, you can't make a list that long, so instead you sort the start and end events and walk
through them in order. That's the *sweep line* of lesson 13.2, and it's the same idea with the empty positions skipped.

### Updates mixed with questions

Difference arrays only work when you read the values after all the updates. If questions come in between updates,
each question would force a full pass to rebuild the values. For that you need a structure that supports both
operations in O(log n): a Fenwick tree or a segment tree, in lesson 32.1. One of the published solutions to Corporate
Flight Bookings uses a Fenwick tree in exactly this way, though for this problem it isn't needed.

## Spotting it in a problem

Look for **many range updates** ("add", "book", "increase every element between") followed by a question about the
**final** values. Look for **intervals** and a question about how many cover a point, or about the busiest moment. The
negative sign is when the problem interleaves updates and questions; then you're in lesson 32.1 territory.

Before you write anything, read carefully whether each range includes its last position. "Flights `first` through
`last`" includes both ends. "Passengers get out at `to`" usually means they're no longer in the car at `to`, so the
range is half-open, and the −v mark goes *at* `to`, not after it. Getting this wrong is the main source of bugs in these
problems.

## Worked problems

### LeetCode 1109 · Corporate Flight Bookings (Medium)

There are `n` flights, numbered 1 to n. Each booking `[first, last, seats]` reserves `seats` seats on every flight from
`first` to `last`, inclusive. Return a list with the total number of seats reserved on each flight.

This is the basic difference array, with one extra detail: the flights are numbered from 1, while our list positions
start at 0. Flight `f` lives at position `f − 1`. So a booking puts `+seats` at position `first − 1` (where the increase
starts) and `−seats` at position `last` (which is the position just after flight `last`, since flight `last` is at
`last − 1`).

```python
--8<-- "dsa/worked/l08_3.py:lc1109"
```

Each booking is O(1) and the final pass is O(n), so the time is O(n + number of bookings), with O(n) extra memory. The
conversion between "numbered from 1" and "positions from 0" is the only thing that makes this a Medium. When a problem
counts from 1, write down where flight 1 and flight n live in your list before you write any code. The tests compare
this with a version that adds the seats flight by flight.

### LeetCode 1094 · Car Pooling (Medium)

A car with `capacity` empty seats drives east. Each trip `[people, from, to]` picks up `people` passengers at kilometre
`from` and drops them off at kilometre `to`. Can all the trips be completed without ever having more passengers than
seats? The car never turns around.

Think of each trip as "add `people` to every kilometre from `from` up to, but not including, `to`". Passengers who get
out at `to` have left the car before anyone new gets in at `to`, so the range is half-open. Then the question is whether
the running total ever exceeds `capacity`. That's a difference array: `+people` at `from`, `−people` at `to`, and one
pass checking the running total.

```python
--8<-- "dsa/worked/l08_3.py:lc1094"
```

Notice that the −people goes *at* `to`, not at `to + 1` as in the previous problem, precisely because of the half-open
range. If you used `to + 1`, two trips where one drops off at kilometre 5 and the other picks up at kilometre 5 would
wrongly count both groups as being in the car together. The time is O(number of trips + furthest kilometre), and the
problem limits kilometres to at most 1,000, so the list is short. If the kilometres could be huge, you'd sort the
pick-up and drop-off events instead, which is the sweep line of lesson 13.2. The tests compare this with checking every
kilometre directly.

## Mistakes people make

The common mistakes are all about the ends of ranges. Making `diff` only n long and crashing when a range ends at the
last position. Placing the −v at `right` instead of `right + 1` for an inclusive range, or at `to + 1` instead of `to`
for a half-open one. Forgetting to convert between counting from 1 and counting from 0. And using a difference array
when questions arrive between updates, which forces a rebuild every time.

## Practice

--8<-- "practice-8.3.md"

## Check yourself

??? question "Starting from 5 zeros, apply (0, 4, +1) and (2, 3, +5). What does diff look like, and the result?"
    diff = [1, 0, 5, 0, −5, −1]. The running totals are [1, 1, 6, 6, 1].

??? question "In Car Pooling, why does the minus mark go at `to` and not at `to + 1`?"
    Passengers get out at `to` before anyone gets in there, so they're not in the car at kilometre `to`. The range is
    `from` up to but not including `to`.

??? question "When would you use a Fenwick tree instead of a difference array?"
    When questions about the current values arrive between updates, so you can't wait until the end to do one pass.

## Follow-ups interviewers ask

??? question "What if questions about the values come between the updates?"
    A difference array only rebuilds the values at the end. For updates and questions mixed together, use a Fenwick tree over the differences or a lazy
    segment tree (lesson 32.2).

??? question "Can you do range additions on a 2D grid the same way?"
    Yes: add v at (r1, c1), subtract it at (r1, c2 + 1) and (r2 + 1, c1), and add it back at (r2 + 1, c2 + 1). A 2D prefix sum then rebuilds the grid.

??? question "Car Pooling with stops up to 10⁹?"
    The array would be too big. Sort the pick-up and drop-off events instead and sweep through them in order, which is the same idea without the array.
<div class="done-box" data-lesson="8.3"></div>
