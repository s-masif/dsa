# 7.2 Variable-size sliding window

*Core · about 75 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [5.2](counting.md), [7.1](sliding-window-fixed.md)*

In the last lesson the window always had the same length. Most real window problems don't give you the length;
finding it is the whole question. "What's the longest stretch of text with no repeated letter?" "What's the shortest
run of days whose rainfall adds up to at least 50 mm?" The answer is a block, but you don't know how long the block
is.

The trick is to let the window breathe. Its right edge moves forward one step at a time, adding items, and its left
edge moves forward only when it has to, removing items until the window satisfies the rule again. Both edges only
ever move right. That single fact is what makes the technique fast, and it's the argument you'll be asked for in an
interview, so we'll spend some time on it.

## The idea, on a real problem

Take the string `"abcabcbb"` and ask for the length of the longest substring with no repeated letter. The answer is
3, for `"abc"`.

The brute force tries every start and every end, which is O(n²) substrings, each needing a check. Let's find the
waste. Suppose the window `"abc"` (positions 0 to 2) is repeat-free, and the next letter, `a` at position 3, is
already inside it. The brute force would throw everything away and start again from position 1. But we know more than
that. Any window that starts at position 0 and reaches position 3 contains two `a`s, so no window starting at 0 can
grow any further. And the part after the first `a`, which is `"bc"`, is still known to be repeat-free. So we only need to
drop letters from the left until the old `a` is gone, then add the new `a`, and carry on.

That is the whole method. Move the right edge one step and add the new item. While the window breaks the rule,
remove the leftmost item and move the left edge. Once the window is valid again, record its length.

<div class="stepper" data-trace="window-unique"></div>

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique-shrink"
```

### Why a loop inside a loop is still O(n)

Here's the part that looks wrong at first. There's a `while` inside a `for`, and by the counting rules of lesson 2.1
that suggests O(n²). But count the work differently. The left edge only ever moves forward, and it never passes the
right edge. Over the whole run it can move at most n times *in total*. So the body of the `while` runs at most n
times altogether, not n times for each letter. Every letter is added to the window once and removed at most once,
which gives O(n) total. This is the "each item is handled at most twice" argument from the amortized analysis of
lesson 2.3. The extra memory is the set of letters in the window, at most the size of the alphabet.

### A shortcut for this particular rule

For "no repeated letter" there's a faster way to shrink. Instead of removing letters one at a time, remember the
position where each letter was last seen, and jump the left edge straight past the earlier copy:

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique"
```

The check `last_seen[ch] >= left` is easy to forget and important. A letter last seen *before* the current window
doesn't count as a repeat. Without the check, the string `"abba"` makes the left edge jump backwards at the final `a`.
The tests compare both versions with a brute force on 2,000 random strings.

## When does this work? The rule must be monotonic

Shrinking from the left is only safe if passing over a start position can never lose an answer. For "longest"
problems, that's true when the rule is *monotonic* in this sense: if a window breaks the rule, every bigger window
that contains it breaks it too. Then, once the window starting at `left` fails, no longer window starting at `left`
can succeed, and we may safely give up on `left`.

"No repeated letter" is monotonic: a window with a repeat still has the repeat if you make it bigger. "Sum at most k"
is monotonic **if all numbers are non-negative**, because adding items can only increase the sum. With negative
numbers it isn't: adding a negative number can bring a too-large sum back under k, so a start we gave up on might
have led to a valid, longer window. Problems about sums with negative numbers need prefix sums and a hash map instead
(lesson 8.2). Checking this property is the first thing to do before you reach for a variable window.

## The kinds of variable windows

Variable windows come in three kinds, and the only real difference between them is *where* you record the answer.

### Longest valid window: shrink while invalid

This is the shape we just used. Grow, then shrink *while the window is invalid*, then record. After the shrinking, the
window is the longest valid one ending at `right`, so recording there catches the overall best.

```text
left = 0
for right in range(n):
    add item right
    while window is invalid:
        remove item left; left += 1
    record right - left + 1
```

### Shortest valid window: shrink while valid

For "shortest" questions the logic flips. Grow until the window becomes valid, then shrink *while it stays valid*,
recording each valid length before you remove the left item. Here's the shortest block of positive numbers with sum at
least `target`:

```python
--8<-- "dsa/u07_sliding_window.py:min-len"
```

When the sum reaches `target`, every shorter window ending at `right` is worth a try, so we record and shrink, record
and shrink, until the sum drops below the target. Again each item enters once and leaves at most once: O(n).

### Counting windows

A third kind asks *how many* windows satisfy the rule. For "longest" style rules there's a neat fact: once the window
`left..right` is the longest valid one ending at `right`, every window that ends at `right` and starts anywhere from
`left` to `right` is valid too, because shrinking a valid window keeps it valid. That's `right − left + 1` windows, so
you add that number at each step instead of recording a maximum. For questions like "exactly k distinct letters", the
usual trick is to count "at most k" and subtract "at most k − 1".

## Spotting it in a problem

The signals are a **contiguous** subarray or substring, a question about the **longest**, **shortest** or **number
of** blocks obeying a rule, and a rule that is monotonic in the sense above. Typical rules are "at most k distinct
letters", "no repeats", "at most k zeros", "sum at least target" with positive numbers, and "contains every letter of
t". If the length is given, use the fixed window of lesson 7.1 instead. If the numbers can be negative and the rule
involves a sum, use prefix sums (lesson 8).

## Worked problems

### LeetCode 1004 · Max Consecutive Ones III (Medium)

You get a list `nums` of 0s and 1s and a number `k`. You may flip at most `k` of the 0s to 1s. What's the longest
block of 1s you can make?

The useful step is to stop thinking about flipping. A block can be turned into all 1s exactly when it contains at
most `k` zeros. So the question becomes: what's the longest block with at most `k` zeros? That's a "longest valid
window" problem, and the rule is monotonic, because adding items can only add zeros. The window state is just one
number, the count of zeros inside it.

```python
--8<-- "dsa/worked/l07_2.py:lc1004"
```

The time is O(n) and the extra memory O(1). Restating the problem in terms of what the window *contains* is the step
to practise. Many window problems hide behind a story ("flip", "replace", "delete") that turns out to mean "at most k of
something".

You may see an even shorter version of this solution online, in which the left edge moves at most one step per
iteration and the window never shrinks. It works because we only care about the best length: once a length has been
achieved, there's no point in looking at shorter windows again. It's clever, but the version above is easier to
explain and to adapt, so learn that one first.

### LeetCode 424 · Longest Repeating Character Replacement (Medium)

Given an uppercase string `s` and a number `k`, you may change at most `k` letters to any other letter. What's the
longest block of one repeated letter you can make?

This is the same disguise as the previous problem. Which letters should we change in a block? Everything except its
most common letter, since keeping the most common letter means changing the fewest. So a block works exactly when
`length − (count of its most common letter) ≤ k`. The window keeps a `Counter` of its letters, and the rule is checked
with `max(counts.values())`.

```python
--8<-- "dsa/u07_sliding_window.py:replacement"
```

Each step calls `max` over at most 26 counts, so the time is O(26·n), which is O(n), and the extra memory is O(26). Is
the rule monotonic? Adding a letter to a block can raise the most common count by at most one while raising the
length by exactly one, so the number of changes needed never goes down. Once a window is invalid, every bigger window
containing it is invalid too.

### LeetCode 76 · Minimum Window Substring (Hard)

Given strings `s` and `t`, return the shortest substring of `s` that contains every letter of `t`, counting repeats.
For `s = "ADOBECODEBANC"` and `t = "ABC"`, the answer is `"BANC"`. If there is no such substring, return `""`.

This is a "shortest valid window" problem, and the rule ("contains every letter of `t`") is monotonic: a window that
contains all of `t` still does when it grows. The challenge is checking the rule quickly. Comparing two whole letter
tables after every step would work, but there's a better way, the same "how many are still wrong" counter we used
for anagrams in lesson 7.1.

We keep a table `need`, starting as the letter counts of `t`, and a number `missing`, starting as `len(t)`. When a
letter enters the window, if `need` still wanted it (its entry was positive), one fewer letter is missing. Either way
its entry goes down by one, and it may go negative, which simply means the window holds more copies than `t` needs.
When `missing` reaches 0, the window is valid, so we record it and start shrinking. When a letter leaves, its entry goes
up by one, and if it becomes positive again the window is missing a needed letter, so `missing` goes up and the
shrinking stops.

```python
--8<-- "dsa/u07_sliding_window.py:min-window"
```

Each letter of `s` enters and leaves at most once, and each update is O(1), so the time is O(len(s) + len(t)) and the
extra memory is O(distinct letters). This problem is hard mainly because of the bookkeeping. If you can explain what
`need` and `missing` mean at every moment, the code follows. The tests compare it with a brute force that tries every
substring in order of length.

## Mistakes people make

Using `if` instead of `while` when shrinking is the most common bug: the window can stay invalid after one removal.
Measuring the window as `right − left` instead of `right − left + 1` is the next. Recording the answer *before* the
window is valid again reports windows that break the rule. And the most expensive mistake is reaching for a variable
window when the rule isn't monotonic, such as sums with negative numbers. The code runs, gives plausible answers,
and is wrong.

## Practice

--8<-- "practice-7.2.md"

## Check yourself

??? question "Why is the grow-and-shrink loop O(n) even though it contains a while loop?"
    Both edges only move forward, and each moves at most n times over the whole run. So all the iterations of both
    loops together add up to O(n).

??? question "Why does 'longest subarray with sum at most k' break the sliding window when numbers can be negative?"
    Adding a negative number lowers the sum, so a window that was too large can become valid again later. Giving up
    on a start position may then throw away a valid, longer answer.

??? question "How would you count the subarrays with at most k zeros?"
    Run the longest-window loop, and at each `right` add `right − left + 1`: every window ending at `right` that
    starts between `left` and `right` has at most k zeros.

## Follow-ups interviewers ask

??? question "Why does the window fail when numbers can be negative?"
    The window relies on growing making things worse and shrinking making them better. With negative numbers, shrinking can increase the sum, so you can't
    tell which way to move. Use prefix sums with a hash map (lesson 8.2).

??? question "Can you count the subarrays instead of finding the longest?"
    Yes, for 'at most' conditions: every time the window is valid with right end r, the subarrays ending at r and starting anywhere from left to r all
    qualify, so add r − left + 1. 'Exactly k' is then 'at most k' minus 'at most k − 1'.

??? question "Minimum Window Substring is O(n) even with the inner while loop. Why?"
    The left pointer only moves forward and never passes the right pointer, so across the whole run it moves at most n times. Together with the right
    pointer's n moves, that's O(n) steps.
<div class="done-box" data-lesson="7.2"></div>
