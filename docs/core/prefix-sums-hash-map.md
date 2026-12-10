# 8.2 Prefix sums with a hash map

*Core · about 60 minutes · builds on [5.1](hash-maps.md), [7.2](sliding-window-variable.md), [8.1](prefix-sums.md)*

This lesson combines two ideas you already have, and the combination is more powerful than either one alone. From
lesson 8.1 you know that the sum of any range is the difference of two prefix sums. From lesson 5.1 you know that a
dict can tell you in O(1) whether you've seen a value before. Put them together and you can count, or find, the
subarrays with a given sum in a single pass, even when the list contains negative numbers.

That last part is the reason this lesson exists. In lesson 7.2 the sliding window handled "subarray with sum at most
k", but only for non-negative numbers, because with negatives the window can't tell which way to move. Prefix sums
with a hash map don't care about signs at all. When a subarray-sum problem has negative numbers or zeros in it, this is
almost always the tool.

## The idea: turn "find a range" into "find an earlier prefix"

Take the question: how many contiguous subarrays of `nums` add up to exactly k? With `nums = [1, 2, 3]` and k = 3
there are two, `[1, 2]` and `[3]`. Checking every subarray is O(n²).

A subarray that starts at position i and ends at position j has sum `prefix[j + 1] − prefix[i]`. We want that to be
k. Rearranged:

\[
prefix[j + 1] - prefix[i] = k \quad\Longleftrightarrow\quad prefix[i] = prefix[j + 1] - k .
\]

Read the right-hand side as a question you can ask at each end position. "My running sum is `total`. How many
*earlier* prefix sums equal `total − k`?" Each such earlier prefix marks the start of a subarray that ends here and sums
to k. And "how many times have I seen this value before?" is a dict lookup. This is the Two Sum move from lesson 5.1,
applied to prefix sums instead of the numbers themselves.

Let's run it by hand on `[1, 2, 3]` with k = 3. Before we start, the dict holds `{0: 1}`, the empty prefix. After the
1, the running sum is 1, we look up 1 − 3 = −2 and find nothing, then record the 1. After the 2, the running sum is 3,
we look up 0 and find it once, which is the subarray `[1, 2]`. After the 3, the running sum is 6, we look up 3 and find
it once, which is the subarray `[3]`. Two subarrays, as expected.

<div class="stepper" data-trace="subarray-sum-k"></div>

```python
--8<-- "dsa/u08_prefix.py:subarray-sum-k"
```

The line `seen[0] = 1` stands for the empty prefix before position 0. Leave it out and every subarray that starts at
position 0 is missed, because its "earlier prefix" is the empty one. The order inside the loop matters too: we look up
*before* recording the current prefix. Recording first would, when k is 0, let the current prefix match itself and
count an empty subarray.

The loop keeps this invariant: before handling position j, `seen` counts the prefix sums of `nums[0:0]` up to
`nums[0:j]`, and `count` is the number of valid subarrays ending before j. Each step does O(1) dict work on average,
so the whole thing is **O(n) time and O(n) extra memory**. The tests compare it with a brute force on 2,000 random
lists containing negatives and zeros.

## The kinds of prefix-plus-map problems

What you store in the dict changes with the question, and so does the value you look up. These are the variants you'll
meet, and seeing them side by side is the fastest way to learn them.

### Counting subarrays with a given sum

Store, for each prefix sum, *how many times* it has appeared, and add that number to the answer at each step. That's
the code above. Using a set instead of counts is a classic bug: if the same prefix sum appears three times, there are
three different subarrays to count, not one.

### The longest (or shortest) subarray with a given sum

Store, for each prefix sum, the *first* position where it appeared. When you meet the same value later, the subarray
between them is as long as possible, so you only ever record a value the first time and never overwrite it. For the
shortest subarray, store the *latest* position instead. The worked problem Contiguous Array below uses the "first
position" version.

### Divisible by k

Two prefix sums leave a subarray whose sum is divisible by k exactly when they have the same remainder after dividing by
k. So store remainders instead of sums, and look up the current remainder itself. The worked problem 974 below shows
it, along with one detail about negative numbers.

### Recoding the values

Sometimes the question doesn't mention sums at all. "The longest subarray with as many 0s as 1s" becomes a sum question
if you count each 0 as −1: equal numbers of each means the subarray sums to 0. "Equal numbers of vowels and consonants",
"balanced parentheses in a substring" and similar problems all yield to the same trick. When a problem asks about
*balance* between two kinds of things, try giving one kind +1 and the other −1.

## Spotting it in a problem

The words to look for are **subarray** or **substring** together with **sum equals k**, **sum divisible by k**,
**equal number of** two things, or **balanced**. The strongest single signal is negative numbers or zeros in a
subarray-sum problem, because they rule out the sliding window. If every number is positive and the question is about
"at most" or "at least", the sliding window of lesson 7.2 works too and uses O(1) memory, so it's the better choice
there.

## Worked problems

### LeetCode 560 · Subarray Sum Equals K (Medium)

Count the contiguous subarrays of `nums` whose sum is exactly `k`. The numbers can be negative.

This is the problem the lesson was built around, and the solution is the code above. What's worth practising is
explaining it, because interviewers often ask *why* a sliding window doesn't work here. With `nums = [1, -1, 1]` and
k = 1, the window `[1]` is valid, then adding −1 makes the sum 0, which is too small, so a window algorithm would grow
the window, but then adding 1 gives `[1, -1, 1]`, which is valid again. Sums with negative numbers don't move in one
direction as the window grows, so there's no safe rule for when to shrink. The prefix-sum method never has to make that
decision: it looks at every end position once and asks about all possible starts in one lookup.

The cost is O(n) time and O(n) extra memory. The tests compare the function with a brute force that adds up every
subarray.

### LeetCode 525 · Contiguous Array (Medium)

Given a list `nums` of 0s and 1s, return the length of the longest subarray with equally many 0s and 1s. For
`[0, 1, 0]` the answer is 2.

Recode each 0 as −1. Now a subarray has equally many 0s and 1s exactly when its recoded sum is 0, which means the
prefix sums at its two ends are equal. So the question becomes: for each position, what's the earliest earlier position
with the same running sum? A dict from running sum to its *first* position answers that. We start it with `{0: -1}`,
meaning "a running sum of 0 before position 0", so that a balanced subarray starting at position 0 is measured
correctly.

```python
--8<-- "dsa/worked/l08_2.py:lc525"
```

The key detail is that we only record a running sum the first time it appears. If we overwrote it with later positions,
we'd measure shorter subarrays and miss the longest one. One pass, O(n) time, and O(n) extra memory for the dict. The
tests compare this with a brute force over all subarrays.

### LeetCode 974 · Subarray Sums Divisible by K (Medium)

Count the non-empty subarrays of `nums` whose sum is divisible by `k`. The numbers can be negative. For
`[4, 5, 0, -2, -3, 1]` and k = 5 the answer is 7.

A subarray sum `prefix[j + 1] − prefix[i]` is divisible by k exactly when the two prefix sums leave the same remainder
on division by k. So instead of counting earlier prefix sums equal to some target, we count earlier prefix sums with
the same remainder as the current one. The dict maps a remainder to how many prefixes had it, and it starts as
`{0: 1}` for the empty prefix.

```python
--8<-- "dsa/worked/l08_2.py:lc974"
```

There's one trap, and it's a language trap rather than an algorithm trap. In Python, `-2 % 5` is 3, so remainders are
always between 0 and k − 1 and the method just works. In Java or C++, `-2 % 5` is −2, so −2 and 3 would be treated as
different remainders even though they mean the same thing, and the count would come out wrong. Published solutions in
those languages add k and take the remainder again. It's worth knowing, because an interviewer may ask about it. The
time is O(n) and the dict holds at most k remainders, so the extra memory is O(min(n, k)).

## Mistakes people make

Forgetting `seen[0] = 1` (or `{0: -1}` in the longest version) misses every subarray that starts at position 0.
Recording the current prefix *before* looking up counts empty subarrays when k is 0. Using a set instead of counts
undercounts when a prefix sum repeats. Overwriting the first position in the "longest" version gives shorter answers.
And using a sliding window for sums with negative numbers gives answers that look plausible and are wrong.

## Practice

--8<-- "practice-8.2.md"

## Check yourself

??? question "Why is a sliding window wrong for 'subarrays summing to k' with negative numbers?"
    Shrinking the window can increase the sum (by removing a negative number) and growing it can decrease the sum, so
    there's no safe rule for moving the edges without missing answers.

??? question "For 'longest subarray with sum k', why store the first position of each prefix sum, not the last?"
    The subarray runs from just after the stored position to the current one, so the earliest position gives the
    longest subarray.

??? question "How would you find the longest substring with equally many vowels and consonants?"
    Count a vowel as +1 and a consonant as −1, then find the longest range with sum 0, storing the first position of
    each running sum.

## Follow-ups interviewers ask

??? question "Why must the map start with {0: 1}?"
    It stands for the empty prefix before the list starts. Without it, subarrays that begin at index 0 are never counted.

??? question "How do you return the longest such subarray instead of the count?"
    Store the first index where each prefix sum appears, not a count. When the same target is found later, the distance between the indices is a candidate
    length.

??? question "Why take the remainder carefully in Subarray Sums Divisible by K?"
    In Python, % with a positive k is never negative, so remainders already line up. In Java or C++, a negative sum gives a negative remainder, and you
    must add k to fix it.
<div class="done-box" data-lesson="8.2"></div>
