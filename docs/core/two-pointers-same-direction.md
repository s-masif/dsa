# 6.2 Two pointers in the same direction

*Core · about 50 minutes · builds on [4.1](arrays.md), [6.1](two-pointers-ends.md)*

In the last lesson the two pointers started at opposite ends and walked towards each other. This lesson keeps the two
pointers but points them the same way. Both start at the left and both only ever move right, but at different speeds
and for different reasons. It sounds like a small change, and it is, but it opens up a whole family of problems
about cleaning up a list *in place*: removing values, removing repeats, moving some values to the back, all without a
second list.

Here is the kind of problem we have in mind. A sorted list contains repeats, say `[1, 1, 2, 3, 3, 3, 4]`, and you have
to keep one copy of each value at the front of the same list and report how many there are. The obvious method is to
delete each repeat as you find it. But deleting from the middle of a Python list shifts every later item one place
left (lesson 4.1), so each deletion costs O(n), and the whole clean-up can cost O(n²). Building a fresh list of
distinct values would be O(n), but the problem asks you not to use extra memory. Two pointers moving in the same
direction give you O(n) time and O(1) extra memory at once.

## The idea: one pointer reads, the other writes

Think of the list as a strip of paper that you're rewriting from left to right. One pointer, `read`, looks at every
item in turn. The other, `write`, marks where the next kept item should go. Everything to the left of `write` is
finished and won't change again. Whenever `read` finds an item worth keeping, we copy it to position `write` and move
`write` one step on. Items that aren't worth keeping are simply passed over.

Let's do it by hand on `[1, 1, 2, 3, 3, 3, 4]`. At the start both pointers are at 0. The first 1 is new, so it's copied
to position 0 (onto itself) and `write` becomes 1. The second 1 equals the last kept value, so we skip it; `write` stays
at 1. The 2 is new, so it's copied to position 1 and `write` becomes 2. The first 3 goes to position 2, the next two
3s are skipped, and the 4 goes to position 3. The front of the list now reads `[1, 2, 3, 4]`, and `write` is 4, which
is exactly the count we have to return. Whatever is left behind position 4 doesn't matter.

<div class="stepper" data-trace="dedupe"></div>

```python
--8<-- "dsa/u06_two_pointers.py:dedupe"
```

Why is it safe to overwrite the list while we're still reading it? Because `write` can never get ahead of `read`.
`write` only moves when `read` has just kept something, so `write <= read` all the time, and we only ever write into
positions that `read` has already looked at. Nothing we still need gets destroyed.

The reason the result is correct is an invariant you can say in one sentence: before each step, `nums[:write]` holds,
in order, one copy of each distinct value among `nums[:read]`. It's true at the start, when both are empty. Each step
keeps it true, because a value is copied exactly when it's different from the last value kept, and in a sorted list
that means it hasn't been kept before. When `read` reaches the end, the invariant says `nums[:write]` is the answer.

Each item is looked at once and does O(1) work, so the method takes **O(n) time and O(1) extra memory**.

## The kinds of same-direction problems

Same-direction pointers show up in three different shapes. The code looks similar in all of them, but the job of each
pointer is different, so it's worth telling them apart.

### Read and write: filtering in place

This is the shape we just used. One pointer reads every item, the other marks the end of the kept part, and the only
thing that changes from problem to problem is the rule for keeping an item. Removing every copy of some value `val`
keeps an item when it isn't `val`. Removing repeats from a sorted list keeps an item when it differs from the last one
kept. Allowing at most two copies of each value keeps an item when fewer than two items have been kept or when it
differs from the item two places back, `nums[write - 2]`. You'll see that rule worked out in full below.

Moving all zeros to the end while keeping the order of everything else is the same shape with one twist: instead of
copying the kept item, we swap it with whatever is at `write`. The non-zero values move forward in their original
order, and the zeros collect behind them.

```python
--8<-- "dsa/u06_two_pointers.py:move-zeroes"
```

### Two sequences, one pointer each

The second shape walks two different sequences side by side, with one pointer in each. Each pointer only moves
forward, and a comparison decides which one moves. Merging two sorted lists is the best-known example: compare the
two front items, take the smaller, move that pointer. You'll write it for linked lists in lesson 11.2 and for merge
sort in lesson 15.1. Checking whether one string is a subsequence of another is a smaller example, and it's the second
worked problem below.

### Fast and slow

In the third shape both pointers walk the *same* sequence, but one moves twice as fast as the other. That sounds like
a curiosity, but it finds the middle of a linked list in one pass (when the fast pointer reaches the end, the slow
one is halfway) and detects cycles (if there's a loop, the fast pointer eventually laps the slow one). This shape
gets its own treatment in lesson 11.2, because it's most useful on linked lists.

## Spotting it in a problem

The words to look for are **in place**, **O(1) extra space**, **remove**, **compact**, and **move all X to the end**.
Problems of this kind usually also say that the **relative order** of the kept items must stay the same, which
rules out the "swap from both ends" partitioning of lesson 6.1, because that scrambles the order.

When a problem involves two sequences that you have to walk in step, such as merging, matching or comparing, think of
one pointer per sequence. And when the problem is about the middle of a list or a possible loop, think of fast and
slow pointers.

A look-alike worth knowing: if the question asks about a contiguous stretch of the list with some property (a
subarray, a substring), the two same-direction pointers are usually the two edges of a *window*. That's the sliding
window technique of lesson 7, which grows out of this one.

## Worked problems

### LeetCode 80 · Remove Duplicates from Sorted Array II (Medium)

You get a sorted list `nums` and must remove repeats in place so that each value appears **at most twice**, keeping
the order. You return the number of items kept, `k`; the judge then looks only at `nums[:k]`.

The first idea is to reuse the dedupe code and compare each item with the item just before it, `nums[read - 1]`. That
fails quickly. You'd need to count how many copies of the current value you've already kept, and keeping that count
correct across runs of different values is fiddly.

There's a much neater rule. The kept part `nums[:write]` is sorted, because we copy items in order from a sorted list.
If the item we're looking at equals `nums[write - 2]`, then the two kept items just before `write` are both equal to it
(anything between them in a sorted list is equal too), so keeping it would make three. If it doesn't equal
`nums[write - 2]`, keeping it is safe. And while fewer than two items are kept, everything is safe.

```python
--8<-- "dsa/worked/l06_2.py:lc80"
```

The loop does O(1) work per item, so the time is O(n) and the extra memory O(1). The same rule with `2` replaced by
any `m` gives "at most m copies", and with `m = 1` it is exactly the dedupe code from the start of the lesson. The tests
compare this function with a version that simply counts copies, on random sorted lists.

### LeetCode 392 · Is Subsequence (Easy)

Given two strings `s` and `t`, decide whether `s` is a subsequence of `t`: whether you can delete some letters from
`t`, without changing the order of the rest, and end up with `s`. For example, `"ace"` is a subsequence of `"abcde"`,
but `"aec"` is not.

The slow way is to try every way of choosing `len(s)` letters from `t`, which grows exponentially. The good way is to
walk through `t` once with a pointer `i` into `s`. Whenever the current letter of `t` matches `s[i]`, we've found the
next letter we were waiting for, so `i` moves on. When `t` runs out, `s` is a subsequence exactly when every letter of
`s` was matched.

```python
--8<-- "dsa/worked/l06_2.py:lc392"
```

Why is it fine to match a letter of `s` with the *first* suitable letter of `t`, instead of saving it for later?
Because matching early never hurts: it leaves more of `t` for the letters still to come. This "take the earliest
match" choice is a small example of a greedy argument, which you'll study in lesson 26.1. The time is O(len(t)) and
the extra memory O(1).

LeetCode adds a follow-up: what if there are a billion strings `s` to check against the same `t`? Then it pays to
preprocess `t` once, recording for each letter the sorted list of positions where it appears, and to use binary
search (lesson 12.2) to jump to the next usable position for each letter of `s`.

### LeetCode 75 · Sort Colors (Medium)

The list `nums` contains only 0s, 1s and 2s (standing for red, white and blue), and you must sort it in place in one
pass, without using a library sort.

A two-pass answer is easy: count the 0s, 1s and 2s, then overwrite the list. That's O(n) and allowed, but the problem
asks for one pass, and the one-pass method is a nice extension of the read-and-write idea with *three* pointers. It's
known as the Dutch national flag algorithm, after the three bands of the Dutch flag.

The list is kept in four regions. Everything before `low` is a 0. Everything from `low` up to just before `mid` is a 1.
Everything from `mid` to `high` hasn't been looked at yet. Everything after `high` is a 2. We look at `nums[mid]`. If
it's a 0, we swap it to the end of the 0-region and move both `low` and `mid` on. If it's a 1, it's already in the
right region, so `mid` moves on. If it's a 2, we swap it to the front of the 2-region and move `high` back, but we
*don't* move `mid`, because the value that just arrived from position `high` hasn't been looked at yet.

```python
--8<-- "dsa/worked/l06_2.py:lc75"
```

Each step either moves `mid` forward or moves `high` back, so the unexplored region shrinks by one every time and the
loop runs at most n times: O(n) time, O(1) extra memory, one pass. The step people most often get wrong is moving `mid`
after swapping with `high`. Try `[2, 0, 1]` by hand with that bug and you'll see the 0 left stranded.

## Mistakes people make

In read-and-write problems, the classic slip is comparing with `nums[read - 1]`, the previous item read, instead of
the last item *kept*. For plain dedupe the two happen to agree, which is why the bug survives until you try a rule
like "at most two copies". Another is returning the list when the problem asks for the count `k`; the judge only
reads `nums[:k]`, so the count is the real answer.

It's also worth checking the empty list and the list of one item by hand. In all the code above the loop simply
doesn't run (or runs once) and the answer comes out right, but you should know that rather than hope it.

## Practice

--8<-- "practice-6.2.md"

## Check yourself

??? question "Why can the write pointer never overwrite an item that hasn't been read yet?"
    `write` only moves forward after `read` has kept an item, so `write <= read` at every moment. Every position we
    write into has already been read.

??? question "Write the keep rule for 'each value may appear at most three times' in a sorted list."
    Keep `nums[read]` if `write < 3` or `nums[read] != nums[write - 3]`.

??? question "In Sort Colors, why doesn't `mid` move after swapping with `high`?"
    The value that came from position `high` hasn't been examined. It might be a 0 or a 2 that still has to move.

## Follow-ups interviewers ask

??? question "Your Move Zeroes swaps a lot. Can you reduce the number of writes?"
    Copy the non-zero values forward with a write pointer, then fill the rest with zeros. Or swap only when the read and write pointers differ. Both keep
    O(n) time.

??? question "Does your removal keep the original order of the kept items?"
    Yes. The write pointer only moves forward and items are written in the order they're read, so relative order is preserved. That's why this pattern is
    used when order matters.

??? question "Sort Colors in one pass. Why must mid not move after swapping with high?"
    The value swapped in from the high end hasn't been looked at yet, so it must be checked before moving on. The value swapped in from low has already
    been seen, so mid can move after that swap.
<div class="done-box" data-lesson="6.2"></div>
