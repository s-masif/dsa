# 12.2 Lower and upper bounds

*Core · about 55 minutes · builds on [12.1](binary-search.md)*

The binary search of lesson 12.1 answers "is this value here?". In practice, that is often not quite the question. Two examples:

- In `[1, 2, 2, 2, 5]`, where does the run of 2s start, and where does it end? Plain binary search returns *some* position of a 2, not always the first one.
  Walking outwards from it to find the edges of the run costs O(n) when the run is long.
- If you search for a 3, which is not there, plain binary search says "not found". But what you wanted to know was where a 3 would go.

This lesson changes the question slightly: from "where is the value?" to "where is the *boundary*?". That small change gives you a second binary-search pattern.
It answers all of these questions, never needs a special case for "not found", and is the form of binary search that you will use most often, including in lesson
12.3.

## The idea: search for a boundary

Ask: *where is the first item that is at least `target`?* Look at the example:

```text
nums      1   2   2   2   5
>= 2 ?    no  yes yes yes yes      lower_bound(2) = 1
>  2 ?    no  no  no  no  yes      upper_bound(2) = 4
```

The list is sorted. So the answers to "is this item at least 2?" form a block of "no", followed by a block of "yes". There is always exactly one place where the "no"s
change into "yes"s. (It may be at the very end, if every answer is "no".)

That position is the *lower bound* of 2:

- If 2 is in the list, it is the first 2.
- If 2 is not in the list, it is where 2 would be inserted.

Either way, the answer exists. So there is no "not found" case.

The *upper bound* asks the same question with "greater than" instead of "at least". It is the position just after the last 2, or the place where 2 would be inserted after
any existing 2s.

```python
--8<-- "dsa/u12_binary_search.py:lower-bound"
```

### Why this loop looks different, and why it's still correct

This loop differs from lesson 12.1 in three ways, all on purpose:

1. **The range is half-open, `[lo, hi)`,** and `hi` starts at `len(nums)`, one past the end. That is because "the end" is a valid answer.
2. **The loop runs while `lo < hi`.** So it stops when the range has shrunk to a single position, `lo == hi`. That position is the answer.
3. **When `nums[mid]` is big enough, we set `hi = mid`, not `mid − 1`.** `mid` might be the first "yes", so it must stay in the range.

**The invariant explains it:**

> Every position before `lo` holds a value less than `target`. Every position from `hi` onwards holds a value of at least `target`.

- **Start:** both statements are about empty sets of positions, so they are true.
- **Keep:** if `nums[mid] < target`, then `mid` and everything before it is a "no", so `lo = mid + 1`. Otherwise, `mid` is a "yes", and so is everything after it, so
  `hi = mid`.
- **Finish:** when `lo == hi`, everything before is "no", and everything from there onwards is "yes". So `lo` is the boundary.

**Does it always end?** `mid` is always strictly less than `hi`, because `(lo + hi) // 2` rounds down and `lo < hi`. So `hi = mid` really does make the range smaller, and
so does `lo = mid + 1`. Each step at least halves the range, so the loop runs O(log n) times.

A walk through `lower_bound([1, 2, 2, 2, 5], 2)`:

| lo | hi | mid | nums[mid] | decision |
| --- | --- | --- | --- | --- |
| 0 | 5 | 2 | 2 | not too small: hi = 2 |
| 0 | 2 | 1 | 2 | not too small: hi = 1 |
| 0 | 1 | 0 | 1 | too small: lo = 1 |
| 1 | 1 | | | lo == hi: answer 1 |

## Using the two bounds

When you have both bounds, many questions become one-liners:

| Question | Answer |
| --- | --- |
| first position of `target` | the lower bound (after checking that it is inside the list and holds `target`) |
| last position of `target` | the upper bound minus one |
| number of copies of `target` | upper bound − lower bound |
| number of items smaller than `target` | the lower bound |
| number of items at most `target` | the upper bound |

Python provides both bounds in the `bisect` module:

- `bisect_left` is the lower bound;
- `bisect_right` is the upper bound.

The tests check that the hand-written versions agree with them on 5,000 random cases.

```pycon
>>> import bisect
>>> nums = [1, 2, 2, 2, 5]
>>> bisect.bisect_left(nums, 2), bisect.bisect_right(nums, 2)
(1, 4)
>>> bisect.bisect_left(nums, 3)        # where 3 would be inserted
4
>>> bisect.bisect_right(nums, 2) - bisect.bisect_left(nums, 2)   # how many 2s
3
```

In an interview, use `bisect` if it is allowed. But be ready to write the loop, because interviewers often ask for it.

**One warning:** `bisect.insort` puts a value into a list at its sorted position. But the insertion still shifts the later items, so it is O(n), not O(log n).

## The kinds of boundary problems

### Positions in a sorted list

First and last positions, counts, insertion points, "how many items are below x". These are the bounds used directly. Find First and Last Position below is the classic.

### The first "yes" of any yes/no question

Nothing in the boundary search needs an actual list. It only needs a question that is "no" for a while, and then "yes" from some point onwards. Examples:

- "Is version v bad?"
- "Is the item at position v at least x?"
- "Can we finish in time at speed v?"

Any such *monotonic* question can be searched for its first "yes". First Bad Version below has no list at all. Lesson 12.3 builds a whole technique on this idea.

### Searching data that isn't fully sorted

Some lists are not sorted, but each comparison still tells you which half contains *an* answer. Two examples work this way:

- a list that has been rotated (lesson 12.3);
- a list where you only need any local peak (Find Peak Element below).

The trick is always to find a comparison that rules out half of the range.

## Spotting it in a problem

Look for:

- "**first** position", "**last** position", "**leftmost**", "**rightmost**";
- "**insert position**", "**how many less than**", "**count of** a value in a sorted list";
- "**the first X that satisfies**".

And whenever you can describe the possibilities as a row of "no" followed by a row of "yes", a boundary search finds where they meet, in O(log n).

## Worked problems

### LeetCode 34 · Find First and Last Position of Element in Sorted Array (Medium)

Given a sorted list `nums` and a `target`, return the first and last positions of `target`, or `[-1, -1]` if it is not there. It must run in O(log n). For
`[5,7,7,8,8,10]` and target 8, the answer is `[3, 4]`.

**The O(log n) requirement rules out one idea:** "find any 8 with binary search, and walk outwards". That is O(n) when all the values are 8.

**Two boundary searches do it:**

- The lower bound is the first 8, if there is an 8 at all.
- The upper bound is one past the last 8.

**The only care needed is the "absent" check.** The lower bound might be `len(nums)` (every value is smaller), or it might point at a different value (8 would be inserted
there). Both mean `[-1, -1]`.

```python
--8<-- "dsa/worked/l12_2.py:lc34"
```

**Cost.** Two O(log n) searches, and O(1) extra memory.

**A neat alternative,** used in some published solutions, finds the last position as `lower_bound(target + 1) − 1`. It works for whole numbers, and it needs only one kind of
search.

The tests compare this with scanning the list, on random sorted lists with many repeats.

### LeetCode 278 · First Bad Version (Easy)

Versions 1 to n of a product were released in order. At some point, one version was bad, and that made every later version bad too. You can call `isBadVersion(v)`. Find the
first bad version with as few calls as possible.

Here the "no, then yes" shape is stated directly: the versions are good, good, …, good, bad, bad, …, bad. We want the first "bad", which is exactly a boundary search.

Version n is known to be bad, so the answer is in `[1, n]`. The loop narrows that range until one version is left.

```python
--8<-- "dsa/worked/l12_2.py:lc278"
```

**Cost.** At most ⌊log₂ n⌋ + 1 calls. Our tests check that bound as well as the answer, by building a fake `isBadVersion` for each case.

**Notice the shape of the updates:**

- `hi = mid` when mid is bad, because it might be the first bad version;
- `lo = mid + 1` when mid is good, because it cannot be.

That pair of updates, together with `while lo < hi`, is the *boundary template*. You will write it again and again.

### LeetCode 162 · Find Peak Element (Medium)

A *peak* is an item that is strictly greater than its neighbours. Positions outside the list count as minus infinity. Neighbouring items are never equal. Return the position
of any peak, in O(log n). For `[1,2,1,3,5,6,4]`, either 1 or 5 is accepted.

The list is not sorted, so it is not obvious that binary search can help. **The key is to compare `nums[mid]` with its right neighbour.**

**Case 1: `nums[mid] < nums[mid + 1]`.** We are walking uphill to the right. Keep walking right. One of two things happens:

- the values keep rising until the end of the list. Then the last item is a peak, because beyond it is minus infinity; or
- at some point they fall. Then the item just before the fall is a peak.

Either way, there is a peak to the right of `mid`.

**Case 2: `nums[mid] > nums[mid + 1]`.** The same argument, going left, says that there is a peak at `mid` or to its left.

So each comparison rules out half of the range, while keeping at least one peak inside it.

```python
--8<-- "dsa/worked/l12_2.py:lc162"
```

The loop uses the boundary template. `mid + 1` is always a valid position, because `mid < hi`. When the range shrinks to one position, that position is a peak.

**Cost.** O(log n) time and O(1) memory.

Several answers can be correct. So our tests do not compare with one fixed answer. They check that the returned position really is a peak, on random lists with no equal
neighbours.

## Mistakes people make

1. **Mixing the two templates.** This is the big one:
   - `while lo <= hi` with `hi = mid` can loop forever;
   - `while lo < hi` with `hi = len(nums) − 1` can never return "the end".
2. **Forgetting the "not found" case.** It returns `len(nums)`, which is not a valid position, or the position of a different value.
3. **`lo = mid` in the boundary template.** It loops forever when `hi = lo + 1`, because then `mid` equals `lo`.

## Practice

--8<-- "practice-12.2.md"

## Check yourself

??? question "In [1, 3, 3, 7], what are lower_bound(3), upper_bound(3) and lower_bound(4)?"
    1, 3 and 3.

??? question "Why is `hi = mid` safe in the boundary loop?"
    `mid` rounds down and `lo < hi`, so `mid < hi`. Setting `hi = mid` always makes the range smaller.

??? question "In Find Peak Element, why is there a peak to the right when `nums[mid] < nums[mid + 1]`?"
    Walking right from `mid`, the values either keep rising to the end, which makes the last item a peak, or they fall at some point, and the item just before the fall
    is a peak.

## Follow-ups interviewers ask

??? question "How do you count how many times x appears in a sorted list?"
    bisect_right(x) − bisect_left(x): two binary searches, O(log n).

??? question "Find Peak Element works on unsorted data. Why is binary search allowed?"
    If the middle is lower than its right neighbour, the values climb to the right, so a peak must exist on that side (the edges count as −∞). Each comparison safely
    removes half of the range.

??? question "What's the loop invariant in your lower-bound search?"
    Everything before lo is less than x, and everything from hi onwards is at least x. When lo meets hi, that is the first position with a value of at least x.
<div class="done-box" data-lesson="12.2"></div>
