# 4.1 Arrays and dynamic arrays

*Core · about 60 minutes · builds on [1.2](../foundations/python-containers.md), [2.3](../foundations/cases-and-amortized.md)*

You've been using Python lists since your first program, and you already know the rough rules from lesson 1.2:
`append` is cheap, `a[i]` is cheap, `insert(0, x)` and `pop(0)` are slow on long lists. This lesson explains *why*.
Once you can picture what a list actually is in memory, you won't need to memorise its costs, because you'll be able
to work them out. And most of the problems in this handbook start from an array, so a clear picture here pays off in
almost every lesson that follows.

The second half of the lesson is about something more practical: the index arithmetic that array problems are full
of. Wrapping around the end of a list, walking a grid row by row, turning a square matrix by a quarter. None of it is
deep, but it's where many off-by-one mistakes come from, so it's worth practising on its own.

## What an array is

An *array* is a row of equally sized slots, stored next to each other in memory. Because every slot has the same
size, the computer can find slot i without looking at any other slot: its address is the start of the array plus
i times the slot size. That's one multiplication and one addition, whether the array holds ten items or ten million.
This is why reading or writing `a[i]` is O(1).

The same layout has a price. The slots have no gaps between them, so if you want to put a new item *in the middle*,
there's nowhere to put it. Every item after that point has to move one slot to the right to make room. Removing an
item from the middle leaves a hole, and every later item has to move one slot to the left to close it. The work is
proportional to the number of items that move. At the end of the array that's zero items; at the front it's all of
them.

<div class="stepper" data-trace="array-insert"></div>

A Python `list` is a *dynamic array*. It keeps some spare slots at the end, so `append` usually just fills the next
spare slot. When the spare slots run out, it allocates a bigger block (larger by a constant factor) and copies
everything across. That copy is expensive, but it happens so rarely that the average cost per `append` is still O(1),
which is what "O(1) amortized" means (lesson 2.3). The slots themselves hold *references* to objects (lesson 1.1), not
the objects, which is how one list can hold a small number and a long string in slots of the same size.

## Inserting and deleting by hand

To make the shifting concrete, here are insertion and deletion written out by hand, on a fixed block of `slots` where
only the first `size` are in use:

```python
--8<-- "dsa/u04_arrays.py:insert"
```

```python
--8<-- "dsa/u04_arrays.py:delete"
```

Look at the direction of each loop, because this is where people slip. Insertion copies from the right end
*backwards*. If it went forwards, the first copy would put the value of slot `index` into slot `index + 1` before that
slot's old value had been moved on, and that value would be lost; the same value would then be copied all the way
along the row. Deletion copies *forwards* for the mirror-image reason. Both functions are checked against
`list.insert` and `del` on 2,000 random cases.

## What each operation costs

It's worth having these in your head as one picture rather than a list of facts. Reading or writing `a[i]` moves
nothing, so it's O(1). Adding or removing at the end moves nothing (apart from the occasional regrowth), so it's O(1)
amortized. Adding or removing at position i moves the `size − i` items after it, so it's O(n − i), which is O(n) at
the front. Searching for a value with `in` or `index` has to compare items one by one until it finds a match, so it's
O(n) in the worst case.

The practical rule follows directly. Lists are excellent when you add and remove at the end and read by position.
When a problem needs fast removal at the front, use a deque (lesson 10.2). When it needs fast "is this value here?"
checks, use a set (lesson 5.1). When it needs the smallest item over and over, use a heap (lesson 19.1).

## The kinds of array problems

Problems that are "just about arrays", without a named technique, mostly fall into three groups. Recognising which
one you're in tells you what to be careful about.

### Rearranging in place

Some problems ask you to move items around inside the list without building a new one: reverse it, rotate it, move
certain values to one end. The cost of building a second list is only O(n) memory, but "in place" is a common
requirement, and the techniques for it, swapping from both ends and read-and-write pointers, are the subject of lessons
6.1 and 6.2. The worked problem 189 below shows a lovely in-place trick based on reversing.

### Index arithmetic: wrap-around

Many problems treat a list as a circle, where the item after the last one is the first one again. The tool for this is
the remainder operator. In a list of length n, the position k steps to the right of i is `(i + k) % n`, and k steps to
the left is `(i − k) % n`. Python's `%` always returns a value between 0 and n − 1 for positive n, even when `i − k` is
negative, which makes this especially convenient. Here's a rotation that builds a new list using exactly that rule:

```python
--8<-- "dsa/u04_arrays.py:rotate"
```

```pycon
>>> nums = [1, 2, 3, 4, 5, 6, 7]
>>> k = 3
>>> [nums[(i - k) % len(nums)] for i in range(len(nums))]   # same result, read instead of write
[5, 6, 7, 1, 2, 3, 4]
```

A related habit: if k can be larger than n, reduce it with `k % n` first. Rotating a list of 7 items by 10 places is the
same as rotating it by 3.

### Index arithmetic: grids

A grid is a list of rows, so `grid[r][c]` is row r, column c. The number of rows is `len(grid)` and the number of
columns is `len(grid[0])`. Always build a grid with a comprehension, as in lesson 1.1. Writing `[[0] * cols] * rows`
creates `rows` references to the *same* row, so changing one cell changes a whole column.

```python
--8<-- "dsa/u04_arrays.py:matrix"
```

Grid problems constantly ask for the neighbours of a cell. Keep the four directions as a list of offsets and check
the bounds before you use a neighbour; that one habit prevents most grid bugs:

```pycon
>>> grid = [[1, 2, 3], [4, 5, 6]]
>>> rows, cols = len(grid), len(grid[0])
>>> r, c = 0, 2
>>> [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
...  if 0 <= r + dr < rows and 0 <= c + dc < cols]
[(1, 2), (0, 1)]
```

Grids come back in a big way in lesson 21.2, where a grid is treated as a graph and searched with BFS and DFS.

## Spotting it in a problem

Every problem with a list in it is an array problem in a weak sense, so the useful question is what makes a problem
*only* about arrays. Look for phrases like "in place", "rotate", "shift", "matrix", "spiral", "diagonal", and
for constraints that rule out extra memory. When the problem asks for something smarter, such as a pair with a
property, a best block, or a count, it usually belongs to one of the technique lessons that follow, and arrays are just
the container.

## Worked problems

### LeetCode 189 · Rotate Array (Medium)

Rotate the list `nums` to the right by `k` steps, in place. For `[1,2,3,4,5,6,7]` and `k = 3`, the result is
`[5,6,7,1,2,3,4]`. The follow-up asks for O(1) extra memory.

There are three natural answers, and comparing them is the real lesson. The first moves the last item to the front, k
times. Each move is an `insert(0, …)`, which shifts the whole list, so that's O(n·k), too slow when both are large. The
second builds a new list with the wrap-around rule from above, which is O(n) time but O(n) extra memory. The third
meets both goals with a trick that looks like magic the first time.

Reverse the whole list, and the last k items end up at the front, but backwards: `[7,6,5,4,3,2,1]`. Now reverse just
the first k items to put them back in order, `[5,6,7,4,3,2,1]`, and reverse the remaining n − k items, `[5,6,7,1,2,3,4]`.
Done. Each reversal is the two-pointer swap from lesson 6.1.

```python
--8<-- "dsa/worked/l04_1.py:lc189"
```

Every item is swapped a constant number of times, so the time is O(n) and the extra memory O(1). Don't forget
`k %= n`: without it, `k` larger than n makes the second and third reversals use positions that don't exist.

### LeetCode 54 · Spiral Matrix (Medium)

Given a matrix, return its values in spiral order: along the top row, down the right column, back along the bottom
row, up the left column, and then the same again one layer further in.

The common first attempt keeps a "direction" and turns whenever the next cell is outside the grid or already visited.
That works, and it's a good way to think about the problem, but it needs a second grid to remember visited cells. A
cleaner method keeps four boundaries, `top`, `bottom`, `left` and `right`, around the part not yet printed. Walk the
top row and move `top` down. Walk the right column and move `right` left. Walk the bottom row and move `bottom` up.
Walk the left column and move `left` right. Repeat while the boundaries haven't crossed.

```python
--8<-- "dsa/worked/l04_1.py:lc54"
```

The two `if` checks are where this problem bites. After walking the top row and the right column, the remaining part
might be a single row or a single column, or nothing at all. Without the checks, a matrix with one row prints that
row twice. Try `[[1, 2, 3]]` and `[[1], [2], [3]]` by hand; those are the cases to test in an interview. Every cell is
printed exactly once, so the time is O(rows × columns), and apart from the output the extra memory is O(1). The tests
compare it with the "turn when blocked" method on random grids of every shape from 1×1 to 6×6.

### LeetCode 48 · Rotate Image (Medium)

Rotate a square n×n matrix by 90 degrees clockwise, in place.

It helps to see where one cell goes. After a clockwise quarter turn, the first row becomes the last column, the
second row becomes the second-to-last column, and so on. In indices, the value at row r, column c moves to row c,
column n − 1 − r. You could move cells around in groups of four following that rule, but the index bookkeeping is easy
to get wrong.

The friendlier method splits the turn into two simple moves. First *transpose* the matrix: swap each cell `[r][c]`
with `[c][r]`, which mirrors it across the main diagonal and turns rows into columns. Then reverse each row, which
mirrors it left to right. Do both to a small example on paper, and you'll see the clockwise turn appear.

```python
--8<-- "dsa/worked/l04_1.py:lc48"
```

Note that the transpose loop starts `c` at `r + 1`. If it started at 0, every pair would be swapped twice and the
matrix would end up unchanged. Each cell is touched a constant number of times: O(n²) time, which is the size of the
input, and O(1) extra memory. For an anticlockwise turn, transpose and then reverse each column, or reverse each row first
and then transpose.

### LeetCode 73 · Set Matrix Zeroes (Medium)

If a cell is 0, set its whole row and its whole column to 0. Do it in place.

The trap is changing cells while you're still looking for zeros. Set the first zero's row to 0 straight away, and the scan later finds those new zeros and
wipes out rows and columns that should have stayed. So split the work in two: first *record* which rows and which columns contain a zero, then make all the changes.

```python
--8<-- "dsa/worked/l04_1.py:lc73"
```

O(rows × cols) time and O(rows + cols) extra memory for the two sets. LeetCode's follow-up asks for O(1) extra memory. The known trick is to use the first row and
first column of the matrix itself as the two records, with one extra flag for whether the first column itself needs clearing, but it's fiddly; give the two-set answer
first and describe the trick if asked. The tests compare it with a version that reads from an untouched copy of the matrix.

## Mistakes people make

Shifting in the wrong direction is the classic hand-written array bug: copy right to left when inserting, left to
right when deleting. A close second is a loop range that's one short, such as `range(len(a) − 1)` when you meant every
item; say out loud which indices your loop visits. Changing a list while looping over it with `for x in a` skips
items; loop over indices or over a copy instead. A negative index by accident is silent in Python, because `a[-1]` is
the last item rather than an error, so check `i >= 0` yourself in index arithmetic. And remember `k % n` whenever a
shift can be larger than the list.

## Practice

--8<-- "practice-4.1.md"

## Check yourself

??? question "Why does insertion copy from right to left?"
    Copying left to right would put slot `index` into `index + 1` before the old value of `index + 1` had been
    moved, so that value would be lost and the same value would be copied all the way along.

??? question "Is `a[len(a) // 2]` cheaper for a short list than a long one?"
    No. Indexing is one address calculation, O(1), whatever the length.

??? question "In Rotate Array, what goes wrong without `k %= n` when n = 3 and k = 5?"
    The second reversal tries to reverse positions 0 to 4 of a list with only three positions. After `k %= n`, k is 2,
    which gives the right rotation.

??? question "How would you rotate a square matrix anticlockwise in place?"
    Transpose it, then reverse each column (or reverse each row first, then transpose).

## Follow-ups interviewers ask

??? question "Can you rotate the array in O(1) extra memory?"
    Yes, with three reversals: reverse the whole list, then reverse the first k items and the remaining n − k items separately. Each item moves a constant
    number of times, so it's O(n) time and O(1) memory. Remember to reduce k modulo n first.

??? question "What changes if the matrix in Rotate Image isn't square?"
    It can't be rotated in place, because an m × n matrix becomes n × m. Build a new matrix where new[c][m − 1 − r] = old[r][c].

??? question "Why is appending to a Python list O(1) if it sometimes has to copy everything?"
    The list grows its storage by a constant factor when it's full, so copies get rarer as it grows. Spread over many appends, the total copying is O(n),
    which is O(1) per append on average (amortized, lesson 2.3).
<div class="done-box" data-lesson="4.1"></div>
