# 7.1 Fixed-size sliding window

*Core · about 50 minutes · builds on [5.2](counting.md), [6.2](two-pointers-same-direction.md)*

Imagine a long row of daily temperatures. Someone asks for the warmest stretch of seven days in a row. You could add up days 1 to 7, then days 2 to 8,
then days 3 to 9, and so on: seven additions each time.

But look at what happens between two neighbouring weeks. Days 2 to 7 are in both of them. When you move from one week to the next, only one day drops
off the front, and one new day joins at the back. Adding the six shared days again is wasted work.

The *sliding window* is the habit of not doing that wasted work:

1. Keep a *summary* of the current block (a sum, a count, a table of letter counts).
2. When the block slides one step to the right, update the summary with the item that came in and the item that went out.

Each slide then costs O(1) instead of O(k), and a job that looked like O(n·k) becomes O(n).

This lesson covers windows of a fixed length k. Lesson 7.2 lets the window grow and shrink, which is where the technique becomes really powerful. But every
idea there rests on what we do here.

## The idea, on paper

Take `nums = [2, 1, 5, 1, 3, 2]` and k = 3. What is the largest sum of three neighbouring items? The direct method adds up every block of three:

```python
--8<-- "dsa/u07_sliding_window.py:fixed-brute"
```

There are n − k + 1 blocks, and each `sum` adds k numbers. So this is O(n·k). When k is about half of n, that is O(n²).

Now write the first two blocks under each other:

```text
block 0:  2 + 1 + 5
block 1:      1 + 5 + 1
```

They share `1 + 5`. From block 0 to block 1, the 2 leaves on the left and the 1 enters on the right. So if the first sum is 8, the second is 8 − 2 + 1 = 7.
We never had to touch the 1 and the 5 in the middle. Continue in the same way:

| block | items | calculation | sum | best so far |
| --- | --- | --- | --- | --- |
| 0 | 2, 1, 5 | 2 + 1 + 5 | 8 | 8 |
| 1 | 1, 5, 1 | 8 − 2 + 1 | 7 | 8 |
| 2 | 5, 1, 3 | 7 − 1 + 3 | 9 | 9 |
| 3 | 1, 3, 2 | 9 − 5 + 2 | 6 | 9 |

The largest sum is 9.

<div class="stepper" data-trace="window-fixed"></div>

```python
--8<-- "dsa/u07_sliding_window.py:fixed"
```

What each important line does:

- `window = sum(nums[:k])` builds the first window.
- `best = window` starts the best value from that first window. (Not from 0: see the worked problems.)
- `for right in range(k, len(nums))`: `right` is the index of the item that enters the window.
- `window += nums[right] - nums[right - k]` adds the new item and removes the old one.

**The one index that you must get right is the one that leaves.** When `right` is the index that enters, the window after the slide runs from `right − k + 1`
to `right`. That is exactly k items. So the index that just dropped out is `right − k`.

If you write `right − k + 1` instead, the window becomes k − 1 items long, and the code still runs with no error. Whenever you write a window, check this on
paper with a small example.

**Why it is correct.** The loop keeps a simple invariant: after it handles index `right`, `window` equals the sum of `nums[right − k + 1 : right + 1]`.

**Cost.** Building the first window takes k steps. Each of the remaining n − k slides is O(1). So the method takes **O(n) time and O(1) extra memory**.

The tests compare it with the direct method on 3,000 random lists, including lists where every number is negative.

## What a window can keep track of

The sum is only the simplest case. A window can carry any summary that you can update in O(1) when one item enters and one item leaves. In practice, fixed
windows come in three kinds, depending on the summary.

### A running total

Sums and averages are the most common case. Two useful tricks avoid division inside the loop:

- The window with the largest average is the window with the largest sum, because every window has the same length k. So compare sums, and divide once at the end.
- If the question compares an average with a threshold, multiply the threshold by k, instead of dividing the sum by k.

Both tricks avoid rounding errors. Both appear in the worked problems below.

### A count of items with some property

"How many vowels are in each block of k letters?" and "How many blocks of k days have more than three rainy days?" are counts.

- When an item enters, add one if it has the property.
- When an item leaves, subtract one if it had the property.

The structure of the code is exactly the same as for the sum.

### A table of counts

The richest kind of summary is a whole table, usually a `Counter` (lesson 5.2) of how many times each letter appears in the window.

This is how you find anagrams. Two strings are anagrams when their letter counts are equal. So a window of length `len(p)` is an anagram of `p` exactly when its
counts equal the counts of `p`.

Here is the direct version. It compares the two tables after every slide:

```pycon
>>> from collections import Counter
>>> def has_permutation(p, s):
...     k = len(p)
...     need, window = Counter(p), Counter(s[:k])
...     if window == need:
...         return True
...     for right in range(k, len(s)):
...         window[s[right]] += 1
...         window[s[right - k]] -= 1
...         if window == need:
...             return True
...     return False
...
>>> has_permutation("ab", "eidbaooo"), has_permutation("ab", "eidboaoo")
(True, False)
```

**Cost.** Comparing two Counters costs time proportional to the number of different letters: at most 26 for lowercase text. So this scan is O(26·n), which is still
O(n). (It needs Python 3.10 or newer, where a zero count compares as equal to a missing letter. Lesson 5.2 explains why.) The worked problem 438 below removes even
that factor of 26.

### What a window can't keep cheaply

A maximum or a minimum does not fit this pattern. Suppose the largest item leaves the window. You cannot know the next largest item without looking at the whole
window again.

There is a clever O(n) way to do it, the *monotonic deque* of lesson 10.4, but it needs a different data structure. If you see that you wrote `max(window)` inside a
sliding loop, that is a sign that you need the deque.

## Spotting it in a problem

**The sign** is a question about **contiguous** blocks (a subarray, a substring, consecutive days) of a **given length k**. The question might ask for:

- the best block;
- the number of blocks that satisfy something;
- whether any block satisfies it.

If the length is not given, and you must find the best length yourself, you are probably looking at the variable-size window of lesson 7.2.

**Two warnings:**

- Watch for "subsequence" in the statement. A subsequence may skip items, so it is not a block, and windows do not apply.
- Watch for negative numbers when the question is about sums with a target. For a fixed k, they cause no trouble. But they break the variable-size window of lesson 7.2.
  That is one reason why prefix sums (lessons 8.1 and 8.2) exist.

## Worked problems

### LeetCode 643 · Maximum Average Subarray I (Easy)

Given `nums` and `k`, return the largest average of any block of k neighbouring numbers. Answers within 10⁻⁵ of the true value are accepted.

This is the window sum from the start of the lesson, with one change: the average. Every block has the same length k. So the block with the largest average is simply
the block with the largest sum. We track sums, and divide once at the end.

**The other detail is the starting value of `best`.** Starting from 0 looks harmless. But if every number is negative, every sum is negative, and 0 would be returned as
the "best". That is not the average of any block. So we start from the sum of the first window instead.

```python
--8<-- "dsa/worked/l07_1.py:lc643"
```

**Cost.** O(n) time and O(1) extra memory.

### LeetCode 1343 · Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold (Medium)

Given `arr`, `k` and `threshold`, count the blocks of length k whose average is at least `threshold`.

Again, a running sum does all the work. The small improvement is to rewrite the condition:

> sum / k ≥ threshold  is the same as  sum ≥ threshold × k  (because k is positive)

The second form uses only whole numbers, so there is no rounding to worry about. We calculate `threshold × k` once before the loop, and compare each window's sum with it.

```python
--8<-- "dsa/worked/l07_1.py:lc1343"
```

**Cost.** O(n) time and O(1) extra memory.

Notice how little changed compared with problem 643. That is typical of fixed windows: when the slide is correct, the rest of the problem is usually a line or two.

### LeetCode 438 · Find All Anagrams in a String (Medium)

Given two strings `s` and `p`, return every starting index in `s` where a block of `len(p)` letters is an anagram of `p`. For `s = "cbaebabacd"` and `p = "abc"`, the
answer is `[0, 6]`, because `"cba"` and `"bac"` are anagrams of `"abc"`.

**A good first answer.** The `has_permutation` code above already does most of the job. Slide a `Counter` across `s`, compare it with the counts of `p`, and record each
match instead of stopping at the first. That is a perfectly good answer, at O(26·n).

**A neater version.** The idea behind it comes up again and again. Instead of comparing two whole tables after every slide, keep:

- one table, `missing`: how many more of each letter the window still needs. A negative number means that the window has too many.
- one number, `wrong`: how many letters currently have the wrong count.

The window is an anagram exactly when `wrong` is 0.

**How one slide updates them:**

- When a letter enters, its entry in `missing` goes down by one. `wrong` changes only in two cases: the entry just became exactly right (0), or it just stopped being
  right (−1).
- When a letter leaves, its entry goes up by one, with the same two checks (it became 0, or it became 1).

So each slide costs O(1), whatever the size of the alphabet.

```python
--8<-- "dsa/worked/l07_1.py:lc438"
```

What each important line does:

- `missing = Counter(p)` and `wrong = len(missing)`: at the start, the window is empty, so every letter of `p` is missing.
- `missing[ch] -= 1` with its two checks: the letter `ch` enters.
- `if right >= k:` the window is longer than k, so the letter `s[right - k]` leaves.
- `if right >= k - 1 and wrong == 0`: the window is full, and every count is exactly right. Record its start.

**Cost.** For strings of lengths n and m, the time is O(n + m). The extra memory is O(number of different letters).

Keeping a count of how many things are "satisfied", instead of checking all of them again, is a trick that you will use again. The hardest window problem of lesson 7.2,
Minimum Window Substring, uses it.

The tests compare this function with a version that builds a new `Counter` for every block. They use random strings over a three-letter alphabet, which produces plenty
of matches.

## Mistakes people make

1. **Removing `nums[right − k + 1]` instead of `nums[right − k]`.** This is the most common bug. It makes the window one item too short.
2. **Forgetting the first window** before the loop starts sliding. If the best block is the first one, you miss it.
3. **Starting `best` at 0.** That is wrong whenever every block sum is negative.
4. **Ignoring the case where k is larger than the list.** LeetCode's limits usually rule it out, but read them. In an interview, ask.

## Practice

--8<-- "practice-7.1.md"

## Check yourself

??? question "Why can't the fixed window track 'the maximum of each window' by itself?"
    You can update a sum by subtracting the item that leaves, but you cannot do that with a maximum. If the item that leaves was the maximum, the new maximum is unknown
    unless you look at the whole window again. That needs a monotonic deque.

??? question "For a window of size k ending at index `right`, which index leaves when it slides to `right + 1`?"
    `right + 1 − k`.

??? question "In problem 438, why does `wrong` only change when an entry becomes 0 or moves away from 0?"
    `wrong` counts the letters whose entry is not 0. Going from 2 to 1, or from −1 to −2, leaves a wrong letter still wrong, so the count does not change.

## Follow-ups interviewers ask

??? question "How would you handle a window over a stream that never ends?"
    Keep the window's items in a deque, and keep its running summary (a sum or a Counter). Each new item is added and the oldest is removed. So each step is O(1),
    whatever the length of the stream.

??? question "Permutation in String with a large alphabet?"
    Compare Counters, but keep track of how many characters currently have matching counts, instead of comparing whole Counters at each step. Then each slide is O(1).

??? question "What if the question is the maximum of each window, not the sum?"
    You can update a sum by subtraction, but not a maximum. Use a monotonic deque (lesson 10.4) to get O(n) overall.
<div class="done-box" data-lesson="7.1"></div>
