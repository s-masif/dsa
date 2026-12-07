# 4.1 Arrays and dynamic arrays

*Core · about 30 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [3.5](../foundations/modular-arithmetic.md)*

**You already know** that `list.append` is O(1) amortized and that `insert` and `pop(0)` are O(n).

**After this lesson you'll be able to** explain *why* an array has those costs, write insertion and deletion by hand,
and handle the index arithmetic that array problems need (wrap-around, 2D grids).

## The problem

You keep a sorted list of scores and a new score arrives that belongs near the front. `scores.insert(1, x)` is one
line, so why is it slow for a long list? To reason about any array problem, you need a picture of what an array is.

## The idea: numbered slots in one row

An **array** is a row of equally sized slots stored next to each other in memory. Because every slot has the same
size, the address of slot i is *start + i × slot size*: one multiplication and one addition, whatever i is. That's
why `a[i]` is O(1).

The price of that layout: slots have no gaps. To put something **in the middle**, every later item must move one slot
to the right to make room.

<div class="stepper" data-trace="array-insert"></div>

A Python `list` is a **dynamic array**: an array with spare slots at the end that grows by a constant factor when full
(lesson 2.3). It stores references to objects (lesson 1.1), so slots are all the same size even if the objects differ.

## The code

Insertion and deletion by hand, on a fixed block of `slots` where only the first `size` are in use:

```python
--8<-- "dsa/u04_arrays.py:insert"
```

```python
--8<-- "dsa/u04_arrays.py:delete"
```

Notice the direction of each loop. Insertion copies **from the right end backwards**; if it went forwards, slot
`index` would overwrite slot `index + 1` before that value had been moved. Deletion copies **forwards** for the mirror
reason. Both functions are checked against `list.insert` and `del` on 2,000 random cases.

## Cost

| Operation | Items moved | Cost |
| --- | --- | --- |
| Read or write `a[i]` | 0 | O(1) |
| Insert or delete at the end | 0 (plus occasional regrowth) | O(1) amortized |
| Insert or delete at index i | size − i | O(n − i), so O(n) at the front |
| Search for a value | up to n compared | O(n) |

## Index arithmetic you'll use constantly

### Wrap-around (circular arrays)

Rotating a list right by k: the item at index i moves to index (i + k) mod n.

```python
--8<-- "dsa/u04_arrays.py:rotate"
```

```pycon
>>> nums = [1, 2, 3, 4, 5, 6, 7]
>>> k = 3
>>> [nums[(i - k) % len(nums)] for i in range(len(nums))]   # same result, read instead of write
[5, 6, 7, 1, 2, 3, 4]
```

### 2D grids

A grid is a list of rows: `grid[r][c]` is row r, column c. The number of rows is `len(grid)` and columns
`len(grid[0])`. Build grids with a comprehension (lesson 1.1), never with `[[0] * cols] * rows`.

```python
--8<-- "dsa/u04_arrays.py:matrix"
```

The four neighbours of a cell are a list of offsets; checking bounds before using them avoids most grid bugs:

```pycon
>>> grid = [[1, 2, 3], [4, 5, 6]]
>>> rows, cols = len(grid), len(grid[0])
>>> r, c = 0, 2
>>> [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
...  if 0 <= r + dr < rows and 0 <= c + dc < cols]
[(1, 2), (0, 1)]
```

## Common mistakes

| Mistake | Symptom | Fix |
| --- | --- | --- |
| Shifting in the wrong direction | Repeated values overwrite the row | Insert: right to left. Delete: left to right |
| `range(len(a) - 1)` when you meant all items | Last item skipped | Say out loud which indices the loop visits |
| Modifying a list while looping over it with `for x in a` | Items skipped | Loop over indices, a copy, or build a new list |
| Negative indices by accident | `a[-1]` silently reads the last item | Check `i >= 0` explicitly in index arithmetic |
| Forgetting `% n` can be needed for k > n | Index out of range | Use `k % n` |

## When to reach for it

Arrays (Python lists) are the default container. Reach for something else when the problem needs **fast inserts or
removals at the front** (deque, lesson 10.2), **fast membership tests** (set, lesson 5.1), or **repeated minimums**
(heap, lesson 19.1).

## Practice

--8<-- "practice-4.1.md"

## Quick check

??? question "Why does insertion copy from right to left?"
    Moving left to right would copy slot `index` into `index + 1` before the old value of `index + 1` had been moved
    on, so that value would be lost and the same value would be copied all the way down.

??? question "Is `a[len(a) // 2]` cheaper for a short list than a long one?"
    No. Indexing is one address calculation, O(1), whatever the length.

<div class="done-box" data-lesson="4.1"></div>
