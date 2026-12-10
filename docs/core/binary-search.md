# 12.1 Binary search on a sorted array

*Core · about 50 minutes · builds on [3.1](../foundations/logs-and-powers.md), [3.3](../foundations/invariants-and-induction.md)*

If someone thinks of a number between 1 and 100 and tells you "higher" or "lower" after each guess, you don't start at
1 and count up. You guess 50, and whatever the answer, half the numbers are gone. Then 25 or 75, and half of what's left
is gone. Seven guesses are always enough, because halving 100 seven times leaves less than one number. That's binary
search, and you've probably been doing it since you were a child.

The idea is simple, but the code is famously easy to get slightly wrong. Jon Bentley reported in his book
*Programming Pearls* that most of the professional programmers he asked to write it got it wrong, and an overflow bug in
the binary search of Java's standard library went unnoticed for about nine years. So this lesson goes slowly. We'll write one version, prove that it's right with an
invariant, and pin down the three details that cause nearly all the bugs. The next two lessons then stretch the same
idea much further than "find a value in a sorted list".

## The idea: throw away half each time

Is `target` in a sorted list, and where? Checking every item is O(n). But because the list is sorted, comparing the
target with *one* item tells you which side the target must be on. Keep a range `lo..hi`, inclusive, where the target
must be if it's anywhere at all. Look at the middle item of the range. If it equals the target, you're done. If it's
smaller than the target, the target can only be to the right of the middle, so move `lo` past the middle. If it's larger,
the target can only be to the left, so move `hi` before the middle.

<div class="stepper" data-trace="binary-search"></div>

```python
--8<-- "dsa/u12_binary_search.py:search"
```

When the target isn't in the list, the range keeps shrinking until it's empty, with `lo` past `hi`, and the loop ends:

<div class="stepper" data-trace="binary-search-miss"></div>

## Why it's correct

The loop keeps one promise, its invariant: if `target` is in `nums`, its position lies between `lo` and `hi`, inclusive.
At the start, `lo = 0` and `hi = n − 1` cover the whole list, so the promise holds. Now suppose it holds and
`nums[mid] < target`. Every position up to `mid` holds a value at most `nums[mid]`, because the list is sorted, so none of
them can be the target, and moving `lo` to `mid + 1` keeps the promise. The other case is the mirror image. The loop ends
either by returning a match, or with `lo > hi`, an empty range, and then the promise says the target isn't there.

The loop also always ends. Each step shrinks `hi − lo` by at least one, because `mid` itself is excluded from the new
range (that's what the `+ 1` and `− 1` are for). And since the range roughly halves each time, there are at most
⌊log₂ n⌋ + 1 steps (lesson 3.1). That's **O(log n) time and O(1) memory**: about 20 steps for a million items and about 30
for a billion. The tests check that bound for every n up to 299 and compare the results with Python's `bisect` module on
5,000 random cases.

## Three details that cause most bugs

The first is the loop condition, `while lo <= hi`, not `<`. When `lo == hi`, one candidate is left and it still has to
be checked. With `<`, searching `[2, 4]` for 4 moves `lo` to 1 and then stops without ever looking at position 1.

The second is the updates, `lo = mid + 1` and `hi = mid − 1`. Writing `lo = mid` instead can loop forever: when
`hi = lo + 1`, the middle is `lo`, and setting `lo = mid` changes nothing. In this "inclusive range" style, `mid` has been
checked, so it must be excluded.

The third is computing the middle. `(lo + hi) // 2` is safe in Python, because Python's integers never overflow. In Java
or C++, `lo + hi` can overflow for very large lists, which is the bug that sat in Java's library, so in those languages
you write `lo + (hi − lo) / 2`. It's worth saying in an interview even when you're writing Python.

## The kinds of binary-search problems

Binary search shows up in more forms than any other technique in this part, which is why it gets three lessons. It
helps to see the whole family at once.

### Finding a value

The plainest kind: is this value here, and where? That's this lesson's code. Variants apply it to data that is sorted
but not stored as a plain list, such as a matrix whose rows continue one another (Search a 2D Matrix below), or to an
"oracle" that only answers "higher" or "lower" (Guess Number below).

### Finding a boundary

Very often the value isn't there, or appears many times, and the question is about *positions*: where would this value be
inserted, where does the first copy start, where does the last copy end, how many values are smaller. These are *lower
bound* and *upper bound* questions, and they need a slightly different loop. That's lesson 12.2. Search Insert Position,
below, is the gentlest example.

### Searching a modified sorted list

A sorted list that has been rotated, or a list that rises and then falls, isn't sorted, but each comparison still tells
you which half to keep, if you think carefully. Those are in lesson 12.2 as well.

### Searching for the answer itself

The most powerful form doesn't search a list at all. It searches the range of possible *answers*, asking "would this
answer be good enough?" at each step. "What's the slowest eating speed that finishes in time?" "What's the smallest
capacity that ships everything in d days?" That's lesson 12.3, and it turns many problems that look like optimisation
into binary search.

## Spotting it in a problem

The plainest signal is **sorted** data and a request to **find** a value or a position. Another is a constraint that
makes O(n) per query too slow: n around 10⁵ with as many queries, or a value range of 10⁹ to search through. And the
broadest signal, which lessons 12.2 and 12.3 develop, is any question where the possibilities split cleanly into a "no"
part followed by a "yes" part. If you can say "below some threshold the answer is no, above it the answer is yes", you can
binary search for the threshold.

## Worked problems

### LeetCode 35 · Search Insert Position (Easy)

Given a sorted list of distinct numbers `nums` and a `target`, return the position of `target` if it's there, and
otherwise the position where it would be inserted to keep the list sorted. It must run in O(log n). For `[1,3,5,6]` and
target 2 the answer is 1.

Both cases are answered by one question: what's the first position whose value is at least `target`? If the target is
present, that's its position. If it isn't, that's exactly where it would go. "The first position with value at least x"
is called the *lower bound* of x, and it's the main subject of the next lesson. Here's a preview of the loop that finds it:

```python
--8<-- "dsa/u12_binary_search.py:lower-bound"
```

It differs from the search above in three ways, all on purpose. The range is half-open, `[lo, hi)`, with `hi` starting
at `len(nums)`, because "insert at the end" is a valid answer. The loop runs while `lo < hi`. And when `nums[mid]` is not
too small, `hi = mid` keeps `mid` in play, because it might be the answer. Lesson 12.2 explains why this version can't
loop forever. The solution to the problem is just `lower_bound(nums, target)`, O(log n) time and O(1) memory, and the
tests compare it with Python's `bisect_left`.

### LeetCode 74 · Search a 2D Matrix (Medium)

You get a matrix where each row is sorted, and the first value of each row is larger than the last value of the row
above. Decide whether `target` is in it, in O(log(rows × columns)) time.

The two rules together say something simple: if you read the matrix row by row, left to right, you get one long sorted
list. So we can binary search that list without building it. Number the cells 0 to rows × columns − 1 in reading order.
Cell number `mid` is in row `mid // cols` and column `mid % cols`, which is the grid arithmetic of lesson 4.1 in reverse.
Everything else is the ordinary binary search.

```python
--8<-- "dsa/worked/l12_1.py:lc74"
```

The time is O(log(rows × columns)) and the extra memory O(1). A common first attempt binary searches for the right row and
then binary searches inside that row. That's also O(log rows + log columns), which is the same thing, but it has two
loops to get right instead of one. Another method starts at the top-right corner and steps left or down; it's O(rows +
columns), slower here, but it's the right answer to a harder variant of the problem in which the rows are
sorted but don't continue one another. The tests check this function against a plain search on random matrices.

### LeetCode 374 · Guess Number Higher or Lower (Easy)

This is the guessing game from the start of the lesson. A number between 1 and n has been picked, and you can call
`guess(x)`, which returns −1 if x is higher than the pick, 1 if x is lower, and 0 if it's right. Find the pick.

There's no list here at all, just an *oracle* that answers comparison questions. Binary search doesn't need a list, only
the ability to compare a candidate with the answer, so the code is the same loop with `guess(mid)` in place of
`nums[mid]`. The only trap is the meaning of the return values: −1 means your guess is too *high*, so you search lower.

```python
--8<-- "dsa/worked/l12_1.py:lc374"
```

At most ⌊log₂ n⌋ + 1 calls to `guess`, so about 31 for the largest n LeetCode allows (2³¹ − 1). Our tests build a fake
`guess` for each pick and also check that the number of calls never goes over that bound. This "binary search over a
range of numbers, using a yes/no question" is the seed of lesson 12.3.

## Mistakes people make

Writing `while lo < hi` with the inclusive-range updates misses the last candidate. Writing `lo = mid` with them can loop
forever. Mixing the two styles, inclusive `[lo, hi]` and half-open `[lo, hi)`, in one function is the root of most binary
search bugs; pick one per loop and stick to it. Forgetting the empty list matters too: with `hi = len(nums) − 1 = −1`, the
inclusive loop doesn't run at all and correctly returns −1, but check it. And in other languages, `(lo + hi) / 2` can
overflow.

## Practice

--8<-- "practice-12.1.md"

## Check yourself

??? question "With `nums = [2, 4]` and `target = 4`, trace the loop."
    lo = 0, hi = 1, mid = 0: 2 < 4, so lo = 1. lo = 1, hi = 1, mid = 1: found. With `while lo < hi` the second
    iteration wouldn't run and the target would be missed.

??? question "Roughly how many comparisons does binary search make on a sorted list of 10⁹ items?"
    About 30, since 2³⁰ is about 10⁹.

??? question "In Search a 2D Matrix with 4 columns, which cell is number 9?"
    Row 9 // 4 = 2 and column 9 % 4 = 1.

## Follow-ups interviewers ask

??? question "Why write mid = lo + (hi − lo) // 2?"
    In languages with fixed-size integers, lo + hi can overflow. Python's integers don't overflow, but writing it this way shows you know the issue.

??? question "Search a 2D matrix where each row and column is sorted, but rows don't continue each other."
    Start at the top-right corner: if the value is too big, move left; if too small, move down. Each step removes a row or a column, so it's O(rows +
    cols).

??? question "How would you search a sorted list whose length you don't know?"
    Double an upper bound (1, 2, 4, 8, ...) until it's past the target or the end, then binary search inside the last range. That's O(log n).
<div class="done-box" data-lesson="12.1"></div>
