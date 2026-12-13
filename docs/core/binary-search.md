# 12.1 Binary search on a sorted array

*Core · about 50 minutes · builds on [3.1](../foundations/logs-and-powers.md), [3.3](../foundations/invariants-and-induction.md)*

Someone thinks of a number between 1 and 100. After each guess, they tell you "higher" or "lower". You do not start at 1 and count up. You guess 50,
and whatever the answer, half the numbers are gone. Then you guess 25 or 75, and half of what is left is gone. Seven guesses are always enough, because
halving 100 seven times leaves less than one number. That is *binary search*, and you have probably done it since you were a child.

The idea is simple, but the code is famously easy to get slightly wrong:

- Jon Bentley reported in his book *Programming Pearls* that most of the professional programmers whom he asked to write it got it wrong.
- An overflow bug in the binary search of Java's standard library was not noticed for about nine years.

So this lesson goes slowly:

1. We write one version.
2. We prove that it is correct, with an invariant.
3. We pin down the three details that cause nearly all the bugs.

The next two lessons then take the same idea much further than "find a value in a sorted list".

## The idea: throw away half each time

Is `target` in a sorted list, and where? Checking every item is O(n). But the list is sorted. So comparing the target with *one* item tells you which side the
target must be on.

Keep a range `lo..hi`, inclusive. If the target is anywhere at all, it is inside this range. Look at the middle item of the range:

- **It equals the target:** you are done.
- **It is smaller than the target:** the target can only be to the right of the middle. Move `lo` past the middle.
- **It is larger than the target:** the target can only be to the left of the middle. Move `hi` before the middle.

<div class="stepper" data-trace="binary-search"></div>

```python
--8<-- "dsa/u12_binary_search.py:search"
```

A walk through `[1, 3, 5, 7, 9, 11]` with target 9:

| lo | hi | mid | nums[mid] | decision |
| --- | --- | --- | --- | --- |
| 0 | 5 | 2 | 5 | 5 < 9: lo = 3 |
| 3 | 5 | 4 | 9 | found at 4 |

When the target is not in the list, the range keeps shrinking until it is empty, with `lo` past `hi`. Then the loop ends:

<div class="stepper" data-trace="binary-search-miss"></div>

## Why it's correct

**The invariant.** The loop keeps one promise: *if `target` is in `nums`, its position is between `lo` and `hi`, inclusive.*

- **Start:** `lo = 0` and `hi = n − 1` cover the whole list. So the promise is true.
- **Keep:** suppose that the promise is true and `nums[mid] < target`. The list is sorted, so every position up to `mid` holds a value of at most `nums[mid]`. None of them
  can be the target. So moving `lo` to `mid + 1` keeps the promise. The other case is the mirror image.
- **Finish:** the loop ends in one of two ways. It returns a match, or it ends with `lo > hi`, an empty range. Then the promise says that the target is not there.

**The loop always ends.** Each step makes `hi − lo` smaller by at least one, because `mid` itself is excluded from the new range. (That is what the `+ 1` and `− 1` are
for.)

**Cost.** The range roughly halves each time. So there are at most ⌊log₂ n⌋ + 1 steps (lesson 3.1). That is **O(log n) time and O(1) memory**: about 20 steps for a
million items, and about 30 for a billion.

The tests check that bound for every n up to 299, and compare the results with Python's `bisect` module on 5,000 random cases.

## Three details that cause most bugs

**1. The loop condition is `while lo <= hi`, not `<`.** When `lo == hi`, one candidate is left, and it still must be checked. With `<`, searching `[2, 4]` for 4 moves
`lo` to 1 and then stops, without ever looking at position 1.

**2. The updates are `lo = mid + 1` and `hi = mid − 1`.** Writing `lo = mid` instead can loop forever. Here is why: when `hi = lo + 1`, the middle is `lo`. Then setting
`lo = mid` changes nothing. In this "inclusive range" style, `mid` has already been checked, so it must be excluded.

**3. How you calculate the middle.**

- `(lo + hi) // 2` is safe in Python, because Python's integers never overflow.
- In Java or C++, `lo + hi` can overflow for very large lists. That is the bug that was in Java's library. In those languages, write `lo + (hi − lo) / 2`.

It is worth saying this in an interview, even when you write Python.

## The kinds of binary-search problems

Binary search appears in more forms than any other technique in this part. That is why it gets three lessons. It helps to see the whole family at once.

### Finding a value

The plainest kind: is this value here, and where? That is this lesson's code. Variants use it on data that is sorted but not stored as a plain list:

- a matrix whose rows continue one another (Search a 2D Matrix below);
- an *oracle* that only answers "higher" or "lower" (Guess Number below).

### Finding a boundary

Very often, the value is not there, or it appears many times, and the question is about *positions*:

- Where would this value be inserted?
- Where does the first copy start? Where does the last copy end?
- How many values are smaller?

These are *lower bound* and *upper bound* questions, and they need a slightly different loop. That is lesson 12.2. Search Insert Position, below, is the gentlest example.

### Searching a modified sorted list

A sorted list that has been rotated, or a list that rises and then falls, is not sorted. But each comparison still tells you which half to keep, if you think carefully.
Lesson 12.2 has the "rises and falls" kind (Find Peak Element), and lesson 12.3 has rotated lists.

### Searching for the answer itself

The most powerful form does not search a list at all. It searches the range of possible *answers*, and at each step asks "would this answer be good enough?". Examples:

- "What is the slowest eating speed that finishes in time?"
- "What is the smallest capacity that ships everything in d days?"

That is lesson 12.3. It changes many problems that look like optimisation into binary search.

## Spotting it in a problem

These signs point to binary search:

- **sorted** data and a request to **find** a value or a position (the plainest sign);
- a limit that makes O(n) per query too slow: n around 10⁵ with as many queries, or a value range of 10⁹ to search through;
- the broadest sign, which lessons 12.2 and 12.3 develop: the possibilities split cleanly into a "no" part followed by a "yes" part.

If you can say "below some threshold the answer is no, and above it the answer is yes", you can binary search for the threshold.

## Worked problems

### LeetCode 35 · Search Insert Position (Easy)

You get a sorted list of different numbers `nums` and a `target`. Return the position of `target` if it is there. Otherwise, return the position where it would be inserted
to keep the list sorted. It must run in O(log n). For `[1,3,5,6]` and target 2, the answer is 1.

**One question answers both cases:** what is the first position whose value is at least `target`?

- If the target is present, that is its position.
- If it is not present, that is exactly where it would go.

"The first position with a value of at least x" is called the *lower bound* of x. It is the main subject of the next lesson. Here is a preview of the loop that finds it:

```python
--8<-- "dsa/u12_binary_search.py:lower-bound"
```

It differs from the search above in three ways, all on purpose:

1. **The range is half-open, `[lo, hi)`,** with `hi` starting at `len(nums)`. That is because "insert at the end" is a valid answer.
2. **The loop runs while `lo < hi`.**
3. **When `nums[mid]` is not too small, `hi = mid` keeps `mid` in play,** because it might be the answer.

Lesson 12.2 explains why this version cannot loop forever.

The solution to the problem is just `lower_bound(nums, target)`: O(log n) time and O(1) memory. The tests compare it with Python's `bisect_left`.

### LeetCode 74 · Search a 2D Matrix (Medium)

You get a matrix where each row is sorted, and the first value of each row is larger than the last value of the row above. Decide whether `target` is in it, in
O(log(rows × columns)) time.

**The two rules together say something simple:** if you read the matrix row by row, from left to right, you get one long sorted list. So we can binary search that list
without building it:

1. Number the cells from 0 to rows × columns − 1, in reading order.
2. Cell number `mid` is in row `mid // cols` and column `mid % cols`. This is the grid arithmetic of lesson 4.1 in reverse.
3. Everything else is the normal binary search.

```python
--8<-- "dsa/worked/l12_1.py:lc74"
```

**Cost.** O(log(rows × columns)) time and O(1) extra memory.

**Two other methods:**

- **Search for the row, then search inside the row.** A common first attempt. It is O(log rows + log columns), which is the same thing. But it has two loops to get right
  instead of one.
- **Start at the top-right corner and step left or down.** It is O(rows + columns), so it is slower here. But it is the correct answer to a harder variant of the problem, in
  which the rows are sorted but do not continue one another.

The tests check this function against a plain search on random matrices.

### LeetCode 374 · Guess Number Higher or Lower (Easy)

This is the guessing game from the start of the lesson. A number between 1 and n has been picked. You can call `guess(x)`. It returns:

- −1 if x is higher than the pick;
- 1 if x is lower than the pick;
- 0 if x is correct.

Find the pick.

**There is no list here at all,** only an *oracle* that answers comparison questions. Binary search does not need a list. It only needs a way to compare a candidate with
the answer. So the code is the same loop, with `guess(mid)` in place of `nums[mid]`.

**The only trap is the meaning of the return values:** −1 means that your guess is too *high*, so you search lower.

```python
--8<-- "dsa/worked/l12_1.py:lc374"
```

**Cost.** At most ⌊log₂ n⌋ + 1 calls to `guess`. That is about 31 for the largest n that LeetCode allows (2³¹ − 1).

Our tests build a fake `guess` for each pick. They also check that the number of calls never goes over that bound.

This idea, "binary search over a range of numbers, using a yes/no question", is the seed of lesson 12.3.

## Mistakes people make

1. **`while lo < hi` with the inclusive-range updates.** It misses the last candidate.
2. **`lo = mid` with the inclusive-range updates.** It can loop forever.
3. **Mixing the two styles,** inclusive `[lo, hi]` and half-open `[lo, hi)`, in one function. This is the root of most binary search bugs. Choose one style for each loop,
   and keep to it.
4. **Forgetting the empty list.** With `hi = len(nums) − 1 = −1`, the inclusive loop does not run at all, and correctly returns −1. But check it.
5. **In other languages, `(lo + hi) / 2`.** It can overflow.

## Practice

--8<-- "practice-12.1.md"

## Check yourself

??? question "With `nums = [2, 4]` and `target = 4`, trace the loop."
    lo = 0, hi = 1, mid = 0: 2 < 4, so lo = 1. Then lo = 1, hi = 1, mid = 1: found. With `while lo < hi`, the second pass would not run, and the target would be missed.

??? question "Roughly how many comparisons does binary search make on a sorted list of 10⁹ items?"
    About 30, because 2³⁰ is about 10⁹.

??? question "In Search a 2D Matrix with 4 columns, which cell is number 9?"
    Row 9 // 4 = 2, and column 9 % 4 = 1.

## Follow-ups interviewers ask

??? question "Why write mid = lo + (hi − lo) // 2?"
    In languages with fixed-size integers, lo + hi can overflow. Python's integers do not overflow, but writing it this way shows that you know the problem.

??? question "Search a 2D matrix where each row and column is sorted, but rows don't continue each other."
    Start at the top-right corner. If the value is too big, move left. If it is too small, move down. Each step removes a row or a column, so it is O(rows + cols).

??? question "How would you search a sorted list whose length you don't know?"
    Double an upper bound (1, 2, 4, 8, ...) until it is past the target or the end. Then binary search inside the last range. That is O(log n).
<div class="done-box" data-lesson="12.1"></div>
