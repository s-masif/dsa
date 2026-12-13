# 6.2 Two pointers in the same direction

*Core · about 50 minutes · builds on [4.1](arrays.md), [6.1](two-pointers-ends.md)*

In lesson 6.1, the two pointers started at opposite ends and walked towards each other. This lesson keeps two pointers, but points them in the same
direction. Both start at the left, and both only move right, but at different speeds and for different reasons.

It is a small change. But it opens a whole family of problems about cleaning up a list *in place*: removing values, removing repeats, moving some values
to the back, all without a second list.

**An example problem.** A sorted list contains repeats, for example `[1, 1, 2, 3, 3, 3, 4]`. You must keep one copy of each value at the front of the same
list, and report how many values there are.

- **The obvious method** deletes each repeat when you find it. But deleting from the middle of a Python list shifts every later item one place left (lesson
  4.1). So each deletion costs O(n), and the whole clean-up can cost O(n²).
- **Building a new list** of the different values would be O(n). But the problem asks you not to use extra memory.
- **Two pointers in the same direction** give you O(n) time and O(1) extra memory together.

## The idea: one pointer reads, the other writes

Think of the list as a strip of paper that you rewrite from left to right. There are two pointers:

- `read` looks at every item in turn.
- `write` marks where the next kept item must go.

Everything to the left of `write` is finished and does not change again. When `read` finds an item that we want to keep, we copy it to position `write` and move
`write` one step forward. Items that we do not want are simply passed over.

Here it is by hand, on `[1, 1, 2, 3, 3, 3, 4]`. At the start, both pointers are at 0.

| read | value | last kept value | decision | write after the step | front of the list |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | none | new: copy to position 0 | 1 | [1] |
| 1 | 1 | 1 | repeat: skip | 1 | [1] |
| 2 | 2 | 1 | new: copy to position 1 | 2 | [1, 2] |
| 3 | 3 | 2 | new: copy to position 2 | 3 | [1, 2, 3] |
| 4 | 3 | 3 | repeat: skip | 3 | [1, 2, 3] |
| 5 | 3 | 3 | repeat: skip | 3 | [1, 2, 3] |
| 6 | 4 | 3 | new: copy to position 3 | 4 | [1, 2, 3, 4] |

The front of the list is now `[1, 2, 3, 4]`, and `write` is 4. That is exactly the count that we must return. What is left after position 4 does not matter.

<div class="stepper" data-trace="dedupe"></div>

```python
--8<-- "dsa/u06_two_pointers.py:dedupe"
```

What the key line does: `if write == 0 or nums[read] != nums[write - 1]` keeps an item when nothing is kept yet, or when the item differs from the *last kept*
value, `nums[write - 1]`.

**Why it is safe to overwrite the list while we are still reading it.** `write` can never get ahead of `read`. `write` moves only when `read` has just kept
something, so `write <= read` at all times. So we only write into positions that `read` has already looked at. Nothing that we still need is destroyed.

**Why the result is correct.** There is an invariant that you can say in one sentence:

> Before each step, `nums[:write]` holds, in order, one copy of each different value among `nums[:read]`.

- It is true at the start, when both parts are empty.
- Each step keeps it true. A value is copied exactly when it is different from the last value kept. In a sorted list, that means it was not kept before.
- When `read` reaches the end, the invariant says that `nums[:write]` is the answer.

**Cost.** Each item is looked at once, with O(1) work. So the method takes **O(n) time and O(1) extra memory**.

## The kinds of same-direction problems

Same-direction pointers appear in three different shapes. The code looks similar in all of them, but each pointer has a different job. So it is worth telling
them apart.

### Read and write: filtering in place

This is the shape that we just used. One pointer reads every item, and the other marks the end of the kept part. The only thing that changes from problem to
problem is the rule for keeping an item:

| Problem | Keep `nums[read]` when … |
| --- | --- |
| remove every copy of some value `val` | it is not `val` |
| remove repeats from a sorted list | it differs from the last item kept |
| allow at most two copies of each value | fewer than two items are kept, or it differs from `nums[write - 2]` |

You will see the last rule worked out in full below.

**Moving all zeros to the end**, while keeping the order of everything else, is the same shape with one change. Instead of copying the kept item, we *swap* it
with the item at `write`. The non-zero values move forward in their original order, and the zeros collect behind them.

```python
--8<-- "dsa/u06_two_pointers.py:move-zeroes"
```

### Two sequences, one pointer each

The second shape walks two different sequences side by side, with one pointer in each. Each pointer only moves forward, and a comparison decides which one moves.

- **Merging two sorted lists** is the best-known example: compare the two front items, take the smaller one, and move that pointer. You will write it for linked
  lists in lesson 11.2 and for merge sort in lesson 15.1.
- **Checking whether one string is a subsequence of another** is a smaller example. It is the second worked problem below.

### Fast and slow

In the third shape, both pointers walk the *same* sequence, but one moves twice as fast as the other. That sounds like a curiosity, but it does two useful things:

- It finds the middle of a linked list in one pass. When the fast pointer reaches the end, the slow one is halfway.
- It detects *cycles* (loops). If there is a loop, the fast pointer eventually passes the slow one again.

This shape gets its own treatment in lesson 11.2, because it is most useful on linked lists.

## Spotting it in a problem

**Words to look for:** **in place**, **O(1) extra space**, **remove**, **compact**, **move all X to the end**.

These problems usually also say that the **relative order** of the kept items must stay the same. That rules out the "swap from both ends" partitioning of lesson
6.1, because that changes the order.

- When a problem has **two sequences that you must walk together** (merging, matching or comparing), think of one pointer for each sequence.
- When the problem is about **the middle of a list or a possible loop**, think of fast and slow pointers.

**A look-alike worth knowing.** If the question asks about a contiguous stretch of the list with some property (a subarray, a substring), the two same-direction
pointers are usually the two edges of a *window*. That is the sliding window technique of lessons 7.1 and 7.2, which grows out of this lesson.

## Worked problems

### LeetCode 80 · Remove Duplicates from Sorted Array II (Medium)

You get a sorted list `nums`. Remove repeats in place so that each value appears **at most twice**, and keep the order. Return the number of items kept, `k`. The
judge then looks only at `nums[:k]`.

**The first idea, and why it is awkward.** Reuse the dedupe code, and compare each item with the item just before it, `nums[read - 1]`. That fails quickly. You would
need to count how many copies of the current value you have already kept, and keeping that count correct across runs of different values is fiddly.

**A much simpler rule.**

1. The kept part `nums[:write]` is sorted, because we copy items in order from a sorted list.
2. Suppose the current item equals `nums[write - 2]`. In a sorted list, everything between two equal values is also equal. So the two kept items just before `write`
   are both equal to the current item, and keeping it would make three copies.
3. If the current item does not equal `nums[write - 2]`, keeping it is safe.
4. While fewer than two items are kept, everything is safe.

```python
--8<-- "dsa/worked/l06_2.py:lc80"
```

**Cost.** The loop does O(1) work for each item. So the time is O(n), and the extra memory is O(1).

**The general rule.** Replace `2` by any `m`, and you get "at most m copies". With `m = 1`, it is exactly the dedupe code from the start of the lesson.

The tests compare this function with a version that simply counts copies, on random sorted lists.

### LeetCode 392 · Is Subsequence (Easy)

You get two strings `s` and `t`. Decide whether `s` is a *subsequence* of `t`: can you delete some letters from `t`, without changing the order of the rest, and get
`s`? For example, `"ace"` is a subsequence of `"abcde"`, but `"aec"` is not.

**The slow way** tries every way to choose `len(s)` letters from `t`. The number of ways grows exponentially.

**The good way** walks through `t` once, with a pointer `i` into `s`:

1. Look at the next letter of `t`.
2. If it matches `s[i]`, we found the letter that we were waiting for, so `i` moves forward.
3. When `t` runs out, `s` is a subsequence exactly when every letter of `s` was matched.

```python
--8<-- "dsa/worked/l06_2.py:lc392"
```

**Why we may match a letter of `s` with the *first* suitable letter of `t`.** Matching early never hurts: it leaves more of `t` for the letters that still have to
come. This "take the earliest match" choice is a small example of a *greedy* argument, which you will study in lesson 26.1.

**Cost.** The time is O(len(t)), and the extra memory is O(1).

**LeetCode's follow-up:** what if there are a billion strings `s` to check against the same `t`? Then it pays to prepare `t` once. For each letter, record the sorted
list of positions where it appears. Then, for each letter of `s`, use binary search (lesson 12.2) to jump to the next usable position.

### LeetCode 75 · Sort Colors (Medium)

The list `nums` contains only 0s, 1s and 2s (they stand for red, white and blue). Sort it in place, in one pass, without a library sort.

**A two-pass answer is easy:** count the 0s, 1s and 2s, then overwrite the list. That is O(n) and allowed. But the problem asks for one pass. The one-pass method is a
clever extension of the read-and-write idea, with *three* pointers. It is called the *Dutch national flag* algorithm, after the three bands of the Dutch flag.

**The four regions.** The list is kept in four regions:

| Region | Contents |
| --- | --- |
| before `low` | all 0s |
| from `low` up to just before `mid` | all 1s |
| from `mid` to `high` | not looked at yet |
| after `high` | all 2s |

**One step.** Look at `nums[mid]`:

- **It is a 0.** Swap it to the end of the 0-region, and move both `low` and `mid` forward.
- **It is a 1.** It is already in the correct region, so only `mid` moves forward.
- **It is a 2.** Swap it to the front of the 2-region, and move `high` back. Do *not* move `mid`: the value that just arrived from position `high` has not been looked at
  yet.

```python
--8<-- "dsa/worked/l06_2.py:lc75"
```

**Cost.** Each step either moves `mid` forward or moves `high` back. So the region that is not looked at yet becomes one smaller every time, and the loop runs at most n
times. That is O(n) time, O(1) extra memory, and one pass.

**The step that people most often get wrong** is moving `mid` after the swap with `high`. Try `[1, 2, 0]` by hand with that bug:

1. `mid` = 0 holds 1, so `mid` moves to 1.
2. `mid` = 1 holds 2. Swap it with position `high` = 2: the list is `[1, 0, 2]`, and `high` becomes 1. The bug also moves `mid` to 2.
3. Now `mid` > `high`, so the loop stops. The result is `[1, 0, 2]`: the 0 is left stranded, because nobody looked at it after the swap.

## Mistakes people make

- **Comparing with `nums[read - 1]`, the previous item read, instead of the last item *kept*.** This is the classic slip in read-and-write problems. For plain dedupe,
  the two happen to agree. That is why the bug survives until you try a rule like "at most two copies".
- **Returning the list when the problem asks for the count `k`.** The judge only reads `nums[:k]`, so the count is the real answer.

It is also worth checking the empty list and a list of one item by hand. In all the code above, the loop simply does not run (or runs once), and the answer is correct.
But you should *know* that, and not only hope it.

## Practice

--8<-- "practice-6.2.md"

## Check yourself

??? question "Why can the write pointer never overwrite an item that hasn't been read yet?"
    `write` only moves forward after `read` has kept an item, so `write <= read` at every moment. Every position that we write into has already been read.

??? question "Write the keep rule for 'each value may appear at most three times' in a sorted list."
    Keep `nums[read]` if `write < 3` or `nums[read] != nums[write - 3]`.

??? question "In Sort Colors, why doesn't `mid` move after swapping with `high`?"
    The value that came from position `high` has not been examined. It might be a 0 or a 2 that still has to move.

## Follow-ups interviewers ask

??? question "Your Move Zeroes swaps a lot. Can you reduce the number of writes?"
    Copy the non-zero values forward with a write pointer, then fill the rest with zeros. Or swap only when the read and write pointers differ. Both keep O(n) time.

??? question "Does your removal keep the original order of the kept items?"
    Yes. The write pointer only moves forward, and items are written in the order in which they are read. So the relative order stays the same. That is why this
    pattern is used when order is important.

??? question "Sort Colors in one pass. Why must mid not move after swapping with high?"
    The value swapped in from the high end has not been looked at yet, so it must be checked before moving on. The value swapped in from low has already been seen, so
    mid can move after that swap.
<div class="done-box" data-lesson="6.2"></div>
