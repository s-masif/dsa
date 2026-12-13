# 8.3 Difference arrays

*Core · about 40 minutes · builds on [8.1](prefix-sums.md)*

Prefix sums made *reading* a range cheap. This lesson does the opposite: it makes *changing* a range cheap.

Suppose that you start with a row of zeros, and you receive a long list of instructions. Each instruction says something like "add 5 to every position
from 10 to 1,000" or "add 2 to every position from 3 to 7".

- If you carry out each instruction with a loop, one instruction can cost O(n).
- So many instructions can cost O(n × number of instructions).

When you only need the final values at the end, there is a much better way.

**The trick is to stop thinking about values and think about *changes*.** A range update does not change much: the values go up by 5 where the range starts,
and come back down by 5 just after it ends. Record only those two changes. Then calculate all the values in one pass at the end.

## The idea, on paper

Take a row of five zeros and the instruction "add 2 to positions 1 to 3". We do not touch positions 1, 2 and 3. Instead, we make two marks in a separate list
called `diff`:

- +2 at position 1, where the increase starts;
- −2 at position 4, just after the increase ends.

```text
update: add 2 to positions 1..3            diff:   0 +2  0  0 -2
running total of diff:                              0  2  2  2  0
```

Now take the running total of `diff`. That is exactly a prefix sum from lesson 8.1. The running total:

- is 0 until position 1;
- jumps to 2 at position 1, and stays at 2;
- drops back to 0 at position 4.

That is the row that we wanted. Two marks did the work of a loop over the whole range.

**Overlapping updates simply add their marks together.** That is what makes this really useful. Apply "add 1 to positions 0 to 4" and "add 5 to positions 2 to 3"
to five zeros:

- `diff` becomes `[1, 0, 5, 0, −5, −1]`;
- its running totals are `[1, 1, 6, 6, 1]`.

That is exactly what you get if you apply both updates by hand.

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

Here is the general version. It takes any number of updates and returns the final row:

```python
--8<-- "dsa/u08_prefix.py:difference"
```

**Why `diff` has n + 1 slots.** It is one longer than the row, so that `right + 1` is always a valid position, even when the range ends at the last position.

**Cost.** Each update is O(1), and the final pass is O(n). So the whole job is **O(n + number of updates)**, instead of O(n × number of updates).

### How this relates to prefix sums

Difference arrays and prefix sums undo each other:

- The prefix sum of a list of differences gives back the values.
- The differences between neighbouring values give back the list of differences.

If you remember one of the two, you can always rebuild the other. In mathematics, the same pair is called *differencing* and *summing*. They are the discrete
relatives of differentiation and integration. That is a good way to remember that they are opposites.

## The kinds of difference-array problems

### Many range updates, read at the end

This is the basic use: bookings, schedules, or "add v to every position in a range", where all the reading happens after all the updates. Corporate Flight
Bookings below is the textbook example.

### How many intervals cover each point

Suppose that every interval adds 1 to the positions it covers. Then the final row tells you, for every point, how many intervals cover it. That answers questions
like:

- "What is the largest number of meetings at the same time?"
- "Is there any moment when the car holds more people than it has seats?"

The worked problem Car Pooling is this kind.

When the coordinates are very large, or are not whole numbers, you cannot make a list that long. Instead, you sort the start events and end events and walk
through them in order. That is the *sweep line* of lesson 13.2. It is the same idea, with the empty positions skipped.

### Updates mixed with questions

Difference arrays only work when you read the values after all the updates. If questions come between updates, each question would force a full pass to rebuild
the values.

For that, you need a structure that supports both operations in O(log n): a Fenwick tree or a segment tree, in lesson 32.1. Some published solutions to Corporate
Flight Bookings use a Fenwick tree in exactly this way, although this problem does not need it.

## Spotting it in a problem

These signs point to a difference array:

- **many range updates** ("add", "book", "increase every element between"), followed by a question about the **final** values;
- **intervals**, with a question about how many cover a point, or about the busiest moment.

The sign against it: the problem mixes updates and questions. Then you need lesson 32.1.

**Before you write anything, check whether each range includes its last position.**

- "Flights `first` through `last`" includes both ends.
- "Passengers get out at `to`" usually means that they are no longer in the car at `to`. So the range is *half-open*, and the −v mark goes *at* `to`, not after it.

Getting this wrong is the main source of bugs in these problems.

## Worked problems

### LeetCode 1109 · Corporate Flight Bookings (Medium)

There are `n` flights, numbered 1 to n. Each booking `[first, last, seats]` reserves `seats` seats on every flight from `first` to `last`, inclusive. Return a list
with the total number of seats reserved on each flight.

This is the basic difference array, with one extra detail: the flights are numbered from 1, but our list positions start at 0. Flight `f` lives at position
`f − 1`. So each booking makes two marks:

- `+seats` at position `first − 1`, where the increase starts;
- `−seats` at position `last`. That is the position just after flight `last`, because flight `last` is at position `last − 1`.

```python
--8<-- "dsa/worked/l08_3.py:lc1109"
```

**Cost.** Each booking is O(1), and the final pass is O(n). So the time is O(n + number of bookings), with O(n) extra memory.

The change between "numbered from 1" and "positions from 0" is the only thing that makes this a Medium problem. When a problem counts from 1, write down where flight
1 and flight n live in your list before you write any code.

The tests compare this with a version that adds the seats flight by flight.

### LeetCode 1094 · Car Pooling (Medium)

A car with `capacity` empty seats drives east. Each trip `[people, from, to]` picks up `people` passengers at kilometre `from` and drops them off at kilometre `to`. Can
the car complete all the trips without ever having more passengers than seats? The car never turns around.

**The model.** Think of each trip as "add `people` to every kilometre from `from` up to, but not including, `to`". The passengers who get out at `to` leave the car
before anyone new gets in at `to`. So the range is half-open.

**The question** then is whether the running total ever goes above `capacity`. That is a difference array:

1. `+people` at `from`;
2. `−people` at `to`;
3. one pass that checks the running total.

```python
--8<-- "dsa/worked/l08_3.py:lc1094"
```

**Notice where the −people goes:** *at* `to`, not at `to + 1` as in the previous problem. That is because of the half-open range. Suppose you used `to + 1`. Then for
one trip that drops off at kilometre 5 and another that picks up at kilometre 5, both groups would wrongly count as being in the car together.

**Cost.** The time is O(number of trips + furthest kilometre). The problem limits the kilometres to at most 1,000, so the list is short.

If the kilometres could be very large, you would sort the pick-up and drop-off events instead. That is the sweep line of lesson 13.2.

The tests compare this with checking every kilometre directly.

## Mistakes people make

The common mistakes are all about the ends of ranges:

1. **Making `diff` only n long.** It crashes when a range ends at the last position.
2. **Putting the −v in the wrong place:** at `right` instead of `right + 1` for an inclusive range, or at `to + 1` instead of `to` for a half-open range.
3. **Forgetting to change between counting from 1 and counting from 0.**
4. **Using a difference array when questions arrive between updates.** That forces a rebuild every time.

## Practice

--8<-- "practice-8.3.md"

## Check yourself

??? question "Starting from 5 zeros, apply (0, 4, +1) and (2, 3, +5). What does diff look like, and the result?"
    diff = [1, 0, 5, 0, −5, −1]. The running totals are [1, 1, 6, 6, 1].

??? question "In Car Pooling, why does the minus mark go at `to` and not at `to + 1`?"
    Passengers get out at `to` before anyone gets in there, so they are not in the car at kilometre `to`. The range is from `from` up to, but not including, `to`.

??? question "When would you use a Fenwick tree instead of a difference array?"
    When questions about the current values arrive between updates, so you cannot wait until the end to do one pass.

## Follow-ups interviewers ask

??? question "What if questions about the values come between the updates?"
    A difference array only rebuilds the values at the end. For updates and questions mixed together, use a Fenwick tree over the differences, or a lazy segment
    tree (lesson 32.2).

??? question "Can you do range additions on a 2D grid the same way?"
    Yes. Add v at (r1, c1), subtract it at (r1, c2 + 1) and at (r2 + 1, c1), and add it back at (r2 + 1, c2 + 1). A 2D prefix sum then rebuilds the grid.

??? question "Car Pooling with stops up to 10⁹?"
    The array would be too big. Sort the pick-up and drop-off events instead, and go through them in order. It is the same idea without the array.
<div class="done-box" data-lesson="8.3"></div>
