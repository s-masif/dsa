# 7.2 Variable-size sliding window

*Core · about 75 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [5.2](counting.md), [7.1](sliding-window-fixed.md)*

In lesson 7.1, the window always had the same length. In most window problems, the length is not given. You must find it. For example:

- What is the longest part of a text that has no repeated letter?
- What is the shortest run of days where the total rainfall is at least 50 mm?

In both questions, the answer is a block of items that are next to each other. But you do not know how long the block is.

The method in this lesson uses a window that can grow and shrink. The window has two edges:

- The **right edge** moves forward one step at a time. Each step adds one item to the window.
- The **left edge** moves forward only when it must. It removes items until the window obeys the rule again.

Both edges move only to the right. They never move back. This one fact makes the method fast. Interviewers often ask you to explain this fact, so this
lesson explains it carefully.

## The idea, on a real problem

**The problem.** Find the length of the longest substring of `"abcabcbb"` that has no repeated letter. (A *substring* is a part of a string with no gaps.)
The answer is 3, for `"abc"`.

**The slow method.** The brute force tries every start position and every end position. That gives O(n²) substrings, and each one must be checked for repeats.

**Where the slow method wastes work.** Look at the window `"abc"` (positions 0 to 2). It has no repeat. The next letter is the `a` at position 3, and the window
already contains an `a`. The brute force stops here and starts again from position 1. It forgets everything that it learned.

But we know two useful facts:

1. Every window that starts at position 0 and reaches position 3 contains two `a`s. So no window that starts at position 0 can get longer. We can stop using
   position 0 as a start.
2. The part after the first `a`, which is `"bc"`, has no repeat. We already checked it, so we do not need to check it again.

So we do not start again. We remove letters from the left until the old `a` is gone. Then we add the new `a` and continue.

**The method in three steps.** For each new item:

1. Move the right edge one step and add the new item.
2. While the window breaks the rule, remove the leftmost item and move the left edge one step.
3. The window now obeys the rule. Record its length if it is the best so far.

<div class="stepper" data-trace="window-unique"></div>

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique-shrink"
```

What each important line does:

- `in_window` is a set of the letters that are now in the window. A set tells you in O(1) time, on average, whether a letter is in it (lesson 5.1).
- `left` is the position of the left edge. `right` is the position of the right edge. The window is `s[left..right]`.
- The `while` loop is step 2. It runs only when the new letter `ch` is already in the window. Each pass removes the leftmost letter from the set and moves `left`
  one step.
- `in_window.add(ch)` adds the new letter. Now the window has no repeat.
- `right - left + 1` is the number of letters in the window. `best` keeps the largest value seen.

**A walk through `"abcabcbb"`.**

| right | letter | letters removed | window after the step | length | best |
| --- | --- | --- | --- | --- | --- |
| 0 | a | none | a | 1 | 1 |
| 1 | b | none | ab | 2 | 2 |
| 2 | c | none | abc | 3 | 3 |
| 3 | a | a | bca | 3 | 3 |
| 4 | b | b | cab | 3 | 3 |
| 5 | c | c | abc | 3 | 3 |
| 6 | b | a, b | cb | 2 | 3 |
| 7 | b | c, b | b | 1 | 3 |

### Why a loop inside a loop is still O(n)

At first this looks wrong. There is a `while` loop inside a `for` loop. With the counting rules of lesson 2.1, that suggests O(n²).

But count the work in a different way. Do not count per letter. Count how far the left edge moves in the whole run:

- The left edge moves only forward.
- The left edge never passes the right edge.
- So the left edge moves at most n times in total.

Each pass of the `while` loop moves the left edge one step. So the body of the `while` loop runs at most n times **in the whole run**, not n times for each letter.

You can see this in the table above. The string has 8 letters. The `while` loop removed 7 letters in total, which is fewer than 8.

Another way to say it: each letter goes into the window once and comes out at most once. That is at most 2n steps, so the time is O(n). This is the "each item is
handled at most twice" argument from the amortized analysis in lesson 2.3.

**Memory.** The extra memory is the set of letters in the window. It can never hold more letters than the string has, or more letters than the alphabet has. So it is
O(min(n, size of the alphabet)).

### A shortcut for this particular rule

For the rule "no repeated letter", there is a quicker way to shrink. Do not remove letters one at a time. Instead, remember the last position of each letter. When a
repeat comes, move the left edge in one jump, to the position just after the earlier copy:

```python
--8<-- "dsa/u07_sliding_window.py:longest-unique"
```

This version is still O(n), like the first one. It is quicker only because each repeat costs one jump instead of many small steps.

**The check `last_seen[ch] >= left` is important.** People often forget it. A letter that was last seen *before* the left edge is not in the window, so it is not a
repeat. Without the check, the left edge can move backwards. Here is what happens with `"abba"`:

1. At position 2, the second `b` is a repeat. The left edge jumps to 2. The window is `"b"`.
2. At position 3, the second `a` arrives. The last `a` was at position 0, which is outside the window.
   - With the check, 0 < 2, so this is not a repeat. The window becomes `"ba"`, with length 2. This is correct.
   - Without the check, the left edge jumps back to 1. The window becomes `"bba"`, with length 3. This is wrong, because `"bba"` has two `b`s.

The tests compare both versions with a brute force on 2,000 random strings.

## When does this work? The rule must be monotonic

When the left edge moves forward, it gives up a start position forever. This is safe only if that start position can never give a better answer.

For "longest" problems, this is true when the rule is **monotonic**. Here, monotonic means: *if a window breaks the rule, every bigger window that contains it also
breaks the rule.*

Why this is enough: when the window that starts at `left` breaks the rule, every longer window that starts at `left` also breaks it. So no window that starts at `left`
can be a better answer, and we can safely move past `left`.

Two examples:

- **"No repeated letter" is monotonic.** If a window has a repeat, a bigger window still has that repeat.
- **"Sum at most k" is monotonic only when all numbers are non-negative.** With non-negative numbers, adding items can only make the sum bigger, so a sum that is too big
  stays too big. With negative numbers, this is false. A negative number can bring a sum that is too big back under k. Then a start position that we gave up on could
  have given a valid, longer window. For sums with negative numbers, use prefix sums and a hash map instead (lesson 8.2).

**Before you use a variable window, always check this property first.**

## The kinds of variable windows

Variable windows come in three kinds. The only real difference between them is *where* you record the answer.

### Longest valid window: shrink while invalid

This is the shape that we just used:

1. Grow.
2. Shrink *while the window is invalid*.
3. Record.

After the shrinking, the window is the longest valid window that ends at `right`. So recording at that point finds the overall best.

```text
left = 0
for right in range(n):
    add item right
    while window is invalid:
        remove item left; left += 1
    record right - left + 1
```

### Shortest valid window: shrink while valid

For "shortest" questions, the logic is the other way round:

1. Grow until the window becomes valid.
2. Then shrink *while it stays valid*. Before each removal, record the current length, because it is valid.

Here is the shortest block of positive numbers with a sum of at least `target`:

```python
--8<-- "dsa/u07_sliding_window.py:min-len"
```

When the sum reaches `target`, every shorter window that ends at `right` is worth trying. So we record and shrink, record and shrink, until the sum drops below the target.

**Cost.** Again, each item enters once and leaves at most once: O(n).

### Counting windows

A third kind asks *how many* windows obey the rule. For "longest" style rules, there is a useful fact:

1. Suppose that the window `left..right` is the longest valid window that ends at `right`.
2. Shrinking a valid window keeps it valid (that is the monotonic property again).
3. So every window that ends at `right` and starts anywhere from `left` to `right` is valid.

That is `right − left + 1` windows. So at each step, add that number, instead of recording a maximum.

For questions like "exactly k different letters", the usual trick is: count the windows with "at most k", and subtract the windows with "at most k − 1".

## Spotting it in a problem

The signs are:

- a **contiguous** subarray or substring;
- a question about the **longest**, the **shortest**, or the **number of** blocks that obey a rule;
- a rule that is monotonic, in the sense above.

Typical rules are: "at most k different letters", "no repeats", "at most k zeros", "sum at least target" with positive numbers, and "contains every letter of t".

Two signs point elsewhere:

- If the length is given, use the fixed window of lesson 7.1 instead.
- If the numbers can be negative and the rule involves a sum, use prefix sums (lesson 8.2).

## Worked problems

### LeetCode 1004 · Max Consecutive Ones III (Medium)

You get a list `nums` of 0s and 1s, and a number `k`. You may flip at most `k` of the 0s to 1s. What is the longest block of 1s that you can make?

**The useful step is to stop thinking about flipping.** A block can become all 1s exactly when it contains at most `k` zeros. So the question becomes: *what is the
longest block with at most `k` zeros?*

That is a "longest valid window" problem. The rule is monotonic, because adding items can only add zeros. The state of the window is just one number: the count of zeros
inside it.

```python
--8<-- "dsa/worked/l07_2.py:lc1004"
```

What each important line does:

- `zeros` counts the zeros in the window.
- `while zeros > k`: too many zeros to flip, so shrink from the left. If the item that leaves is a 0, the count goes down.
- `best = max(best, right - left + 1)`: the window is valid again, so record its length.

**Cost.** O(n) time and O(1) extra memory.

**The step to practise** is restating the problem in terms of what the window *contains*. Many window problems hide behind a story ("flip", "replace", "delete") that
turns out to mean "at most k of something".

You may see an even shorter version of this solution online. In it, the left edge moves at most one step in each pass, and the window never shrinks. It works because we
only care about the best length: when a length has been reached, there is no point in looking at shorter windows again. It is clever. But the version above is easier to
explain and to adapt, so learn that one first.

### LeetCode 424 · Longest Repeating Character Replacement (Medium)

You get an uppercase string `s` and a number `k`. You may change at most `k` letters to any other letter. What is the longest block of one repeated letter that you can
make?

**This is the same disguise as the previous problem.** Which letters should we change in a block? Everything except its most common letter. Keeping the most common
letter means changing the fewest letters. So a block works exactly when:

> length − (count of its most common letter) ≤ k

The window keeps a `Counter` of its letters, and checks the rule with `max(counts.values())`.

```python
--8<-- "dsa/u07_sliding_window.py:replacement"
```

**Cost.** Each step calls `max` over at most 26 counts. So the time is O(26·n), which is O(n). The extra memory is O(26).

**Is the rule monotonic?** When you add a letter to a block:

- the length goes up by exactly one;
- the count of the most common letter goes up by at most one.

So the number of changes needed never goes down. When a window is invalid, every bigger window that contains it is also invalid.

### LeetCode 76 · Minimum Window Substring (Hard)

You get strings `s` and `t`. Return the shortest substring of `s` that contains every letter of `t`, counting repeats. For `s = "ADOBECODEBANC"` and `t = "ABC"`, the
answer is `"BANC"`. If there is no such substring, return `""`.

This is a "shortest valid window" problem. The rule ("contains every letter of `t`") is monotonic: a window that contains all of `t` still does when it grows.

**The challenge is checking the rule quickly.** Comparing two whole letter tables after every step would work. But there is a better way: the same "how many are still
wrong" counter that we used for anagrams in lesson 7.1.

**The state of the window:**

- `need` is a table that starts as the letter counts of `t`.
- `missing` is a number that starts as `len(t)`: how many letters of `t` the window does not cover yet.

**When a letter enters the window:**

1. If `need` still wanted it (its entry was positive), one fewer letter is missing.
2. Either way, its entry goes down by one. It may go negative. That only means that the window holds more copies than `t` needs.

**When `missing` reaches 0,** the window is valid. Record it, and start to shrink.

**When a letter leaves the window:** its entry goes up by one. If the entry becomes positive again, the window is now missing a needed letter. So `missing` goes up, and
the shrinking stops.

```python
--8<-- "dsa/u07_sliding_window.py:min-window"
```

**Cost.** Each letter of `s` enters and leaves at most once, and each update is O(1). So the time is O(len(s) + len(t)), and the extra memory is O(number of different
letters).

This problem is hard mainly because of the bookkeeping. If you can explain what `need` and `missing` mean at every moment, the code follows.

The tests compare it with a brute force that tries every substring, in order of length.

## Mistakes people make

1. **Using `if` instead of `while` when shrinking.** This is the most common bug. After one removal, the window can still be invalid.
2. **Measuring the window as `right − left` instead of `right − left + 1`.**
3. **Recording the answer *before* the window is valid again.** This reports windows that break the rule.
4. **Using a variable window when the rule is not monotonic**, such as sums with negative numbers. This is the most expensive mistake. The code runs, gives answers that
   look reasonable, and is wrong.

## Practice

--8<-- "practice-7.2.md"

## Check yourself

??? question "Why is the grow-and-shrink loop O(n) even though it contains a while loop?"
    Both edges only move forward, and each one moves at most n times over the whole run. So all the passes of both loops together add up to O(n).

??? question "Why does 'longest subarray with sum at most k' break the sliding window when numbers can be negative?"
    Adding a negative number lowers the sum. So a window that was too large can become valid again later. If we give up on a start position, we may then lose a valid,
    longer answer.

??? question "How would you count the subarrays with at most k zeros?"
    Run the longest-window loop. At each `right`, add `right − left + 1`: every window that ends at `right` and starts between `left` and `right` has at most k zeros.

## Follow-ups interviewers ask

??? question "Why does the window fail when numbers can be negative?"
    The window depends on two facts: growing makes things worse, and shrinking makes things better. With negative numbers, shrinking can increase the sum, so you cannot
    tell which way to move. Use prefix sums with a hash map (lesson 8.2).

??? question "Can you count the subarrays instead of finding the longest?"
    Yes, for 'at most' conditions. Every time the window is valid with right end r, the subarrays that end at r and start anywhere from left to r all qualify. So add
    r − left + 1. 'Exactly k' is then 'at most k' minus 'at most k − 1'.

??? question "Minimum Window Substring is O(n) even with the inner while loop. Why?"
    The left pointer only moves forward and never passes the right pointer. So over the whole run, it moves at most n times. Together with the n moves of the right
    pointer, that is O(n) steps.
<div class="done-box" data-lesson="7.2"></div>
