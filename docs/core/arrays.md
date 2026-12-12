# 4.1 Arrays and dynamic arrays

*Core · about 60 minutes · builds on [1.2](../foundations/python-containers.md), [2.3](../foundations/cases-and-amortized.md)*

You have used Python lists since your first program. From lesson 1.2, you already know the rough rules:

- `append` is cheap;
- `a[i]` is cheap;
- `insert(0, x)` and `pop(0)` are slow on long lists.

This lesson explains *why*. When you can picture what a list really is in memory, you do not need to memorise its costs. You can work them out.
Most problems in this handbook start from an array, so a clear picture here helps in almost every later lesson.

The second half of the lesson is more practical. It is about the *index arithmetic* that array problems are full of: going round the end of a
list, walking a grid row by row, turning a square matrix by a quarter. None of it is deep. But many off-by-one mistakes come from it, so it is worth
practising on its own.

## What an array is

An *array* is a row of slots that all have the same size, stored next to each other in memory.

**Why reading `a[i]` is fast.** Every slot has the same size. So the computer can calculate where slot i is, without looking at any other slot:

> address of slot i = start of the array + i × size of one slot

That is one multiplication and one addition. It is the same work for an array of ten items and an array of ten million items. That is why reading
or writing `a[i]` is O(1).

**Why inserting in the middle is slow.** The same layout has a cost. There are no gaps between the slots. So if you want to put a new item *in the
middle*, there is no free place for it. Every item after that point must move one slot to the right, to make room.

Removing an item from the middle has the opposite problem. It leaves a hole, and every later item must move one slot to the left to close it.

The work is proportional to the number of items that move:

- at the end of the array, no items move;
- at the front, all of them move.

<div class="stepper" data-trace="array-insert"></div>

**How a Python list grows.** A Python `list` is a *dynamic array*: an array that can grow. It keeps some free slots at the end, so `append` usually
only fills the next free slot. When there are no free slots left, the list gets a bigger block of memory (bigger by a constant factor) and copies
everything into it.

That copy is expensive. But it happens so rarely that the average cost of each `append` is still O(1). That is what "O(1) amortized" means (lesson 2.3).

**Why one list can hold different kinds of objects.** The slots do not hold the objects themselves. They hold *references* to objects (lesson 1.1). All
references have the same size. So one list can hold a small number and a long string, in slots of the same size.

## Inserting and deleting by hand

To make the shifting concrete, here are insertion and deletion written out by hand. They work on a fixed block called `slots`, where only the first
`size` slots are in use:

```python
--8<-- "dsa/u04_arrays.py:insert"
```

```python
--8<-- "dsa/u04_arrays.py:delete"
```

**Look at the direction of each loop.** This is where people make mistakes.

Insertion copies from the right end *backwards*. Here is why, with slots `[a, b, c, d, _]` and `x` inserted at index 1:

1. Copy slot 3 into slot 4: `[a, b, c, d, d]`.
2. Copy slot 2 into slot 3: `[a, b, c, c, d]`.
3. Copy slot 1 into slot 2: `[a, b, b, c, d]`.
4. Put `x` into slot 1: `[a, x, b, c, d]`.

Each copy writes into a slot whose old value was already moved. Now imagine that the loop went forwards. The first copy would put `b` into slot 2 *before*
`c` was moved. So `c` would be lost, and the next copies would spread `b` along the whole row.

Deletion copies *forwards*, for the mirror-image reason.

Both functions are checked against `list.insert` and `del` on 2,000 random cases.

## What each operation costs

Keep these costs in your head as one picture, not as a list of facts. The picture is "how many items must move?":

| Operation | Items that move | Cost |
| --- | --- | --- |
| Read or write `a[i]` | none | O(1) |
| Add or remove at the end | none (except the rare regrowth) | O(1) amortized |
| Add or remove at position i | the `size − i` items after i | O(n − i), so O(n) at the front |
| Search for a value with `in` or `index` | none, but items are compared one by one until a match | O(n) in the worst case |

The practical rule follows directly:

- Lists are excellent when you add and remove at the end, and read by position.
- For fast removal at the front, use a deque (lesson 10.2).
- For fast "is this value here?" checks, use a set (lesson 5.1).
- For the smallest item again and again, use a heap (lesson 19.1).

## The kinds of array problems

Problems that are "only about arrays", with no named technique, mostly fall into three groups. When you know which group a problem is in, you know what to be
careful about.

### Rearranging in place

Some problems ask you to move items inside the list, without building a new list. Examples: reverse it, rotate it, or move certain values to one end.

A second list costs only O(n) memory. But "in place" is a common requirement. The techniques for it are swapping from both ends, and a read pointer with a write
pointer. They are the subject of lessons 6.1 and 6.2. Worked problem 189 below shows a clever in-place trick that uses reversal.

### Index arithmetic: wrap-around

Many problems treat a list as a circle, where the item after the last item is the first item again. The tool for this is the remainder operator `%`
(lesson 3.5). In a list of length n:

- the position k steps to the right of i is `(i + k) % n`;
- the position k steps to the left of i is `(i − k) % n`.

For positive n, Python's `%` always returns a value between 0 and n − 1, even when `i − k` is negative. That makes this especially convenient.

Here is a rotation that builds a new list with exactly that rule:

```python
--8<-- "dsa/u04_arrays.py:rotate"
```

```pycon
>>> nums = [1, 2, 3, 4, 5, 6, 7]
>>> k = 3
>>> [nums[(i - k) % len(nums)] for i in range(len(nums))]   # same result, read instead of write
[5, 6, 7, 1, 2, 3, 4]
```

A related habit: if k can be larger than n, first reduce it with `k % n`. Rotating a list of 7 items by 10 places is the same as rotating it by 3.

### Index arithmetic: grids

A grid is a list of rows. So `grid[r][c]` is row r, column c.

- The number of rows is `len(grid)`.
- The number of columns is `len(grid[0])`.

Always build a grid with a comprehension, as in lesson 1.1. `[[0] * cols] * rows` makes `rows` references to the *same* row, so a change to one cell changes a
whole column.

```python
--8<-- "dsa/u04_arrays.py:matrix"
```

Grid problems often ask for the *neighbours* of a cell (the cells above, below, left and right of it). Keep the four directions as a list of offsets. Check the
bounds before you use a neighbour. That one habit prevents most grid bugs:

```pycon
>>> grid = [[1, 2, 3], [4, 5, 6]]
>>> rows, cols = len(grid), len(grid[0])
>>> r, c = 0, 2
>>> [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
...  if 0 <= r + dr < rows and 0 <= c + dc < cols]
[(1, 2), (0, 1)]
```

Here the cell (0, 2) is in the top-right corner, so only two of its four neighbours are inside the grid.

Grids come back in a big way in lesson 21.2. There, a grid is treated as a graph and searched with BFS and DFS.

## Spotting it in a problem

Every problem with a list in it is an array problem in a weak sense. So the useful question is: what makes a problem *only* about arrays?

- Look for words like "in place", "rotate", "shift", "matrix", "spiral" and "diagonal".
- Look for limits that do not allow extra memory.

Sometimes the problem asks for something smarter, such as a pair with a property, the best block, or a count. Then it usually belongs to one of the technique
lessons that follow, and the array is only the container.

## Worked problems

### LeetCode 189 · Rotate Array (Medium)

Rotate the list `nums` to the right by `k` steps, in place. For `[1,2,3,4,5,6,7]` and `k = 3`, the result is `[5,6,7,1,2,3,4]`. The follow-up asks for O(1)
extra memory.

There are three natural answers. Comparing them is the real lesson.

1. **Move the last item to the front, k times.** Each move is an `insert(0, …)`, which shifts the whole list. So this is O(n·k). That is too slow when both are
   large.
2. **Build a new list with the wrap-around rule** from above. That is O(n) time, but O(n) extra memory.
3. **Three reversals.** This meets both goals. The first time you see it, it looks like magic.

Here is the third method, step by step:

1. Reverse the whole list. The last k items are now at the front, but backwards: `[7,6,5,4,3,2,1]`.
2. Reverse only the first k items, to put them back in order: `[5,6,7,4,3,2,1]`.
3. Reverse the remaining n − k items: `[5,6,7,1,2,3,4]`.

Done. Each reversal is the two-pointer swap from lesson 6.1.

```python
--8<-- "dsa/worked/l04_1.py:lc189"
```

What each important line does:

- `reverse(i, j)` swaps the items at both ends of the range, then moves both ends one step towards the middle, until they meet.
- `k %= n` removes full turns: rotating by n changes nothing, so only the remainder matters.
- The three `reverse` calls are the three steps above.

**Cost.** Every item is swapped a constant number of times. So the time is O(n), and the extra memory is O(1).

**Do not forget `k %= n`.** Without it, if k is larger than n, the second reversal uses positions that do not exist, and Python raises an `IndexError`.

### LeetCode 54 · Spiral Matrix (Medium)

Given a matrix, return its values in spiral order: along the top row, down the right column, back along the bottom row, up the left column. Then do the same
again, one layer further in.

**The common first attempt** keeps a "direction" and turns whenever the next cell is outside the grid or already visited. That works, and it is a good way to
think about the problem. But it needs a second grid to remember which cells were visited.

**A cleaner method** keeps four boundaries around the part that is not printed yet: `top`, `bottom`, `left` and `right`. Then it repeats four moves while the
boundaries have not crossed:

1. Walk the top row, then move `top` down.
2. Walk the right column, then move `right` left.
3. Walk the bottom row, then move `bottom` up.
4. Walk the left column, then move `left` right.

```python
--8<-- "dsa/worked/l04_1.py:lc54"
```

**The two `if` checks are where this problem catches people.** After the top row and the right column, the part that is left might be a single row, a single
column, or nothing at all. Without the checks, a matrix with one row prints that row twice. Try `[[1, 2, 3]]` and `[[1], [2], [3]]` by hand. Those are the cases
to test in an interview.

**Cost.** Every cell is printed exactly once, so the time is O(rows × columns). Apart from the output, the extra memory is O(1).

The tests compare it with the "turn when blocked" method on random grids of every shape from 1×1 to 6×6.

### LeetCode 48 · Rotate Image (Medium)

Rotate a square n×n matrix by 90 degrees clockwise, in place.

**Where one cell goes.** After a clockwise quarter turn, the first row becomes the last column, the second row becomes the second-to-last column, and so on. In
indices: the value at row r, column c moves to row c, column n − 1 − r.

You could move the cells in groups of four with that rule. But the index bookkeeping is easy to get wrong.

**The friendlier method** splits the turn into two simple moves:

1. *Transpose* the matrix: swap each cell `[r][c]` with `[c][r]`. This mirrors the matrix across the main diagonal (from top-left to bottom-right), so rows
   become columns.
2. Reverse each row. This mirrors the matrix from left to right.

Try both moves on a small example on paper. You will see the clockwise turn appear:

```text
1 2 3      transpose      1 4 7      reverse rows      7 4 1
4 5 6     ---------->     2 5 8     ------------->     8 5 2
7 8 9                     3 6 9                        9 6 3
```

```python
--8<-- "dsa/worked/l04_1.py:lc48"
```

The transpose loop starts `c` at `r + 1`. That is important. If it started at 0, every pair would be swapped twice, and the matrix would end up unchanged.

**Cost.** Each cell is touched a constant number of times. So the time is O(n²), which is the size of the input, and the extra memory is O(1).

For an anticlockwise turn, transpose and then reverse each column. Or reverse each row first, and then transpose.

### LeetCode 73 · Set Matrix Zeroes (Medium)

If a cell is 0, set its whole row and its whole column to 0. Do it in place.

**The trap** is to change cells while you are still looking for zeros. Suppose you set the first zero's row to 0 immediately. Later, the scan finds those new
zeros, and it clears rows and columns that should not change.

**The fix** splits the work into two passes:

1. First, *record* which rows and which columns contain a zero.
2. Then make all the changes.

```python
--8<-- "dsa/worked/l04_1.py:lc73"
```

**Cost.** O(rows × cols) time, and O(rows + cols) extra memory for the two sets.

LeetCode's follow-up asks for O(1) extra memory. The known trick uses the first row and the first column of the matrix itself as the two records, plus one extra
flag that says whether the first column itself must be cleared. It is fiddly. Give the two-set answer first, and describe the trick if the interviewer asks.

The tests compare it with a version that reads from an unchanged copy of the matrix.

## Mistakes people make

- **Shifting in the wrong direction.** This is the classic bug in hand-written array code. Copy from right to left when you insert, and from left to right when
  you delete.
- **A loop range that is one too short**, such as `range(len(a) − 1)` when you want every item. Say out loud which indices your loop visits.
- **Changing a list while you loop over it** with `for x in a`. This skips items. Loop over the indices, or over a copy.
- **A negative index by accident.** Python does not report an error, because `a[-1]` is the last item. So in index arithmetic, check `i >= 0` yourself.
- **Forgetting `k % n`** when a shift can be larger than the list.

## Practice

--8<-- "practice-4.1.md"

## Check yourself

??? question "Why does insertion copy from right to left?"
    If it copied from left to right, it would put slot `index` into `index + 1` before the old value of `index + 1` was moved. That value would be lost, and the
    same value would be copied all the way along.

??? question "Is `a[len(a) // 2]` cheaper for a short list than a long one?"
    No. Indexing is one address calculation, O(1), whatever the length.

??? question "In Rotate Array, what goes wrong without `k %= n` when n = 3 and k = 5?"
    The second reversal tries to reverse positions 0 to 4 of a list that has only three positions, so Python raises an `IndexError`. After `k %= n`, k is 2,
    which gives the correct rotation.

??? question "How would you rotate a square matrix anticlockwise in place?"
    Transpose it, then reverse each column. (Or reverse each row first, then transpose.)

## Follow-ups interviewers ask

??? question "Can you rotate the array in O(1) extra memory?"
    Yes, with three reversals. Reverse the whole list. Then reverse the first k items, and separately reverse the remaining n − k items. Each item moves a
    constant number of times, so it is O(n) time and O(1) memory. Remember to reduce k modulo n first.

??? question "What changes if the matrix in Rotate Image isn't square?"
    It cannot be rotated in place, because an m × n matrix becomes n × m. Build a new matrix where new[c][m − 1 − r] = old[r][c].

??? question "Why is appending to a Python list O(1) if it sometimes has to copy everything?"
    When the list is full, it grows its storage by a constant factor. So the copies happen less and less often as the list grows. Over many appends, the total
    copying is O(n), which is O(1) for each append on average (amortized, lesson 2.3).
<div class="done-box" data-lesson="4.1"></div>
