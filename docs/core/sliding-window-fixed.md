# 7.1 Fixed-size sliding window

*Core · about 50 minutes · builds on [5.2](counting.md), [6.2](two-pointers-same-direction.md)*

Imagine reading a long row of daily temperatures and being asked for the warmest stretch of seven days in a row. You
could add up days 1 to 7, then days 2 to 8, then 3 to 9, and so on, seven additions each time. But look at what
happens between two neighbouring weeks. Days 2 to 7 are in both of them. Moving from one week to the next, only one
day drops off the front and one new day joins at the back. Re-adding the six shared days is wasted work.

The sliding window is the habit of not doing that wasted work. You keep a summary of the current block (a sum, a
count, a table of letter counts), and when the block slides one step to the right, you update the summary with the
item that came in and the item that went out. Each slide then costs O(1) instead of O(k), and a job that looked like
O(n·k) becomes O(n).

This lesson covers windows of a fixed length k. The next lesson lets the window grow and shrink, which is where the
technique becomes really powerful, but every idea there rests on what we do here.

## The idea, on paper

Take `nums = [2, 1, 5, 1, 3, 2]` and k = 3, and ask for the largest sum of three neighbouring items. The direct
method sums every block of three:

```python
--8<-- "dsa/u07_sliding_window.py:fixed-brute"
```

There are n − k + 1 blocks and each `sum` adds k numbers, so this is O(n·k). When k is about half of n, that's
O(n²).

Now write the first two blocks under each other:

```text
block 0:  2 + 1 + 5
block 1:      1 + 5 + 1
```

They share `1 + 5`. Going from block 0 to block 1, the 2 leaves on the left and the 1 enters on the right. So if the
first sum is 8, the second is 8 − 2 + 1 = 7, and we never had to touch the 1 and 5 in the middle. Keep doing that:
the third block is 7 − 1 + 3 = 9, and the fourth is 9 − 5 + 2 = 6. The largest is 9.

<div class="stepper" data-trace="window-fixed"></div>

```python
--8<-- "dsa/u07_sliding_window.py:fixed"
```

The one index you have to get right is the one that leaves. When `right` is the index entering the window, the window
after the slide runs from `right − k + 1` to `right`, which is exactly k items, so the index that just dropped out is
`right − k`. If you write `right − k + 1` instead, the window quietly shrinks to k − 1 items, and the code still runs
without complaint. Check this on paper with a small example whenever you write a window.

The loop keeps a simple invariant: after handling index `right`, `window` equals the sum of
`nums[right − k + 1 : right + 1]`. Building the first window takes k steps, and each of the remaining n − k slides is
O(1), so the method takes **O(n) time and O(1) extra memory**. The tests compare it with the direct method on 3,000
random lists, including lists where every number is negative.

## What a window can keep track of

The sum is only the simplest case. A window can carry any summary that you can update in O(1) when one item enters
and one leaves. In practice, fixed windows come in three kinds, depending on what the summary is.

### A running total

Sums and averages are the most common case. A useful trick is to avoid division inside the loop: the window with the
largest average is the window with the largest sum, so compare sums and divide once at the end. If the question
compares an average with a threshold, multiply the threshold by k instead of dividing the sum. Both tricks avoid
rounding errors, and both appear in the worked problems below.

### A count of items with some property

"How many vowels are in each block of k letters?" or "how many blocks of k days have more than three rainy days?" are
counts. When an item enters, add one if it has the property; when one leaves, subtract one if it had it. The structure
of the code is exactly the same as for the sum.

### A table of counts

The richest kind of summary is a whole table, usually a `Counter` (lesson 5.2) of how many times each letter appears in
the window. This is how you find anagrams: two strings are anagrams when their letter counts are equal, so a window of
length `len(p)` is an anagram of `p` exactly when its counts equal the counts of `p`. Here's the direct version, which
compares the two tables after every slide:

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

Comparing two Counters costs time proportional to the number of distinct letters, at most 26 for lowercase text, so
this scan is O(26·n), which is still O(n). (It relies on Python 3.10 or newer, where a zero count compares equal to a
missing letter; lesson 5.2 explains why.) The worked problem 438 below removes even that factor of 26.

### What a window can't keep cheaply

A maximum or minimum doesn't fit this pattern. When the largest item leaves the window, you have no idea what the
next largest is without looking at everything again. There is a clever O(n) way to do it, the monotonic deque of
lesson 10.4, but it needs a different data structure. If you catch yourself writing `max(window)` inside a sliding
loop, that's a sign you need the deque.

## Spotting it in a problem

The signal is a question about **contiguous** blocks (a subarray, a substring, consecutive days) of a **given length
k**. The question might ask for the best block, the number of blocks that satisfy something, or whether any block
satisfies it. If the length isn't given and you have to find the best length yourself, you're probably looking at the
variable-size window of the next lesson.

Watch out for "subsequence" in the statement. A subsequence may skip items, so it isn't a block, and windows don't
apply. Also watch out for negative numbers when the question is about sums with a target. For fixed k they cause no
trouble, but they break the variable-size window of lesson 7.2, which is one reason prefix sums (lesson 8) exist.

## Worked problems

### LeetCode 643 · Maximum Average Subarray I (Easy)

Given `nums` and `k`, return the largest average of any block of k neighbouring numbers. Answers within 10⁻⁵ of the
true value are accepted.

This is the window sum from the start of the lesson with one twist, the average. Since every block has the same
length k, the block with the largest average is simply the block with the largest sum, so we track sums and divide
once at the end. The other detail is the starting value of `best`. Starting from 0 looks harmless, but if every number
is negative, every sum is negative and 0 would be returned as the "best", which isn't the average of any block. We
start from the first window's sum instead.

```python
--8<-- "dsa/worked/l07_1.py:lc643"
```

The time is O(n) and the extra memory is O(1).

### LeetCode 1343 · Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold (Medium)

Given `arr`, `k` and `threshold`, count the blocks of length k whose average is at least `threshold`.

Again, a running sum does all the work. The small improvement is to rewrite the condition. "sum / k ≥ threshold" is
the same as "sum ≥ threshold × k" because k is positive, and the second form uses only whole numbers, so there's no
rounding to worry about. We compute `threshold × k` once before the loop and compare each window's sum with it.

```python
--8<-- "dsa/worked/l07_1.py:lc1343"
```

O(n) time and O(1) extra memory. Notice how little changed compared with problem 643. That's typical of fixed windows:
once you have the slide right, the rest of the problem is usually a line or two.

### LeetCode 438 · Find All Anagrams in a String (Medium)

Given two strings `s` and `p`, return every starting index in `s` where a block of `len(p)` letters is an anagram of
`p`. For `s = "cbaebabacd"` and `p = "abc"`, the answer is `[0, 6]`, because `"cba"` and `"bac"` are anagrams of
`"abc"`.

The `has_permutation` code above already does most of the job: slide a `Counter` across `s` and compare it with the
counts of `p`, recording each match instead of stopping at the first. That's a perfectly good answer at O(26·n).

There's a neater version, though, and the idea behind it comes up again and again. Instead of comparing two whole
tables after every slide, keep a single table `missing` saying how many more of each letter the window still needs
(a negative number means the window has too many), and a single number `wrong`: how many letters currently have the
wrong count. The window is an anagram exactly when `wrong` is 0. When a letter enters, its entry in `missing` goes down
by one, and `wrong` only changes if that entry just became exactly right (0) or just stopped being right (−1). When a
letter leaves, the entry goes up by one, with the same two checks. Each slide now costs O(1), no matter how big the
alphabet is.

```python
--8<-- "dsa/worked/l07_1.py:lc438"
```

The time is O(n + m) for lengths n and m of the two strings, and the extra memory is O(distinct letters). Keeping a
count of how many things are "satisfied" instead of re-checking all of them is a trick you'll use again for the hardest
window problem of the next lesson, Minimum Window Substring. The tests compare this function with a version that builds
a fresh `Counter` for every block, on random strings over a three-letter alphabet, which produces plenty of matches.

## Mistakes people make

The most common bug is removing `nums[right − k + 1]` instead of `nums[right − k]`, which makes the window one item
too short. The second is forgetting to look at the very first window before the loop starts sliding; if the best
block is the first one, you'll miss it. The third is starting `best` at 0, which is wrong whenever every block sum is
negative. And the fourth is ignoring the case where k is larger than the list. LeetCode's constraints usually rule
it out, but read them, and in an interview, ask.

## Practice

--8<-- "practice-7.1.md"

## Check yourself

??? question "Why can't the fixed window track 'the maximum of each window' by itself?"
    A sum can be updated by subtracting the item that leaves, but a maximum can't. If the item that leaves was the
    maximum, the new maximum is unknown without looking at the whole window again. That needs a monotonic deque.

??? question "For a window of size k ending at index `right`, which index leaves when it slides to `right + 1`?"
    `right + 1 − k`.

??? question "In problem 438, why does `wrong` only change when an entry becomes 0 or moves away from 0?"
    `wrong` counts letters whose entry isn't 0. Going from 2 to 1, or from −1 to −2, leaves a wrong letter still
    wrong, so the count doesn't change.

## Follow-ups interviewers ask

??? question "How would you handle a window over a stream that never ends?"
    Keep the window's items in a deque and its running summary (a sum or a Counter). Each new item is added and the oldest removed, so each step is O(1)
    whatever the stream's length.

??? question "Permutation in String with a large alphabet?"
    Compare Counters, but track how many characters currently have matching counts instead of comparing whole Counters each step. Then each slide is O(1).

??? question "What if the question is the maximum of each window, not the sum?"
    A sum can be updated by subtraction, a maximum can't. Use a monotonic deque (lesson 10.4) to get O(n) overall.
<div class="done-box" data-lesson="7.1"></div>
