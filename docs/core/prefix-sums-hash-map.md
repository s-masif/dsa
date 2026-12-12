# 8.2 Prefix sums with a hash map

*Core · about 60 minutes · builds on [5.1](hash-maps.md), [7.2](sliding-window-variable.md), [8.1](prefix-sums.md)*

This lesson combines two ideas that you already have. The combination is more powerful than either one alone:

- From lesson 8.1: the sum of any range is the difference of two prefix sums.
- From lesson 5.1: a dict can tell you in O(1) whether you have seen a value before.

Together, they let you count or find the subarrays with a given sum in one pass, even when the list contains negative numbers.

That last part is the reason why this lesson exists. In lesson 7.2, the sliding window handled "subarray with sum at most k", but only for non-negative
numbers. With negative numbers, the window cannot tell which way to move. Prefix sums with a hash map do not care about signs at all. When a subarray-sum
problem has negative numbers or zeros in it, this is almost always the tool.

## The idea: turn "find a range" into "find an earlier prefix"

**The question.** How many contiguous subarrays of `nums` add up to exactly k? With `nums = [1, 2, 3]` and k = 3, there are two: `[1, 2]` and `[3]`. Checking every
subarray is O(n²).

**The algebra.** A subarray that starts at position i and ends at position j has the sum `prefix[j + 1] − prefix[i]`. We want that sum to be k. Rearranged:

\[
prefix[j + 1] - prefix[i] = k \quad\Longleftrightarrow\quad prefix[i] = prefix[j + 1] - k .
\]

**The question that you ask at each end position.** Read the right-hand side as a question:

> "My running sum is `total`. How many *earlier* prefix sums equal `total − k`?"

Each such earlier prefix marks the start of a subarray that ends here and sums to k. And "how many times have I seen this value before?" is a dict lookup. This is the
Two Sum move from lesson 5.1, used on prefix sums instead of on the numbers themselves.

**By hand, on `[1, 2, 3]` with k = 3.** Before we start, the dict holds `{0: 1}`: the empty prefix.

| item | running sum | look up (sum − 3) | found | subarray found | dict after recording |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | −2 | 0 times | none | {0: 1, 1: 1} |
| 2 | 3 | 0 | 1 time | `[1, 2]` | {0: 1, 1: 1, 3: 1} |
| 3 | 6 | 3 | 1 time | `[3]` | {0: 1, 1: 1, 3: 1, 6: 1} |

Two subarrays, as expected.

<div class="stepper" data-trace="subarray-sum-k"></div>

```python
--8<-- "dsa/u08_prefix.py:subarray-sum-k"
```

**Two details are important:**

1. **`seen[0] = 1`** stands for the empty prefix before position 0. If you leave it out, every subarray that starts at position 0 is missed, because its "earlier prefix"
   is the empty one.
2. **The order inside the loop.** We look up *before* we record the current prefix. If we recorded first, then when k is 0, the current prefix would match itself and
   count an empty subarray.

**Why it is correct.** The loop keeps this invariant: before it handles position j,

- `seen` counts the prefix sums of `nums[0:0]` up to `nums[0:j]`;
- `count` is the number of valid subarrays that end before j.

**Cost.** Each step does O(1) dict work on average. So the whole method is **O(n) time and O(n) extra memory**.

The tests compare it with a brute force on 2,000 random lists that contain negative numbers and zeros.

## The kinds of prefix-plus-map problems

What you store in the dict changes with the question, and so does the value that you look up. Here are the variants that you will meet. Seeing them side by side is the
fastest way to learn them.

| Question | Dict key | Dict value | Look up |
| --- | --- | --- | --- |
| count subarrays with sum k | prefix sum | how many times it appeared | `total − k` |
| longest subarray with sum k | prefix sum | *first* position where it appeared | `total − k` |
| shortest subarray with sum k | prefix sum | *latest* position where it appeared | `total − k` |
| count subarrays with sum divisible by k | prefix sum mod k | how many times it appeared | the current remainder itself |

### Counting subarrays with a given sum

Store, for each prefix sum, *how many times* it has appeared. At each step, add that number to the answer. That is the code above.

Using a set instead of counts is a classic bug. If the same prefix sum appears three times, there are three different subarrays to count, not one.

### The longest (or shortest) subarray with a given sum

Store, for each prefix sum, the *first* position where it appeared. When you meet the same target later, the subarray between them is as long as possible. So record a
value only the first time, and never overwrite it.

For the shortest subarray, store the *latest* position instead.

The worked problem Contiguous Array below uses the "first position" version.

### Divisible by k

Two prefix sums leave a subarray whose sum is divisible by k exactly when they have the same remainder after division by k. So store remainders instead of sums, and look
up the current remainder itself.

The worked problem 974 below shows it, with one detail about negative numbers.

### Recoding the values

Sometimes the question does not mention sums at all. Example: "the longest subarray with as many 0s as 1s". It becomes a sum question if you count each 0 as −1. Then
"equal numbers of each" means "the subarray sums to 0".

"Equal numbers of vowels and consonants", "balanced parentheses in a substring" and similar problems all yield to the same trick. When a problem asks about a *balance*
between two kinds of things, try giving one kind +1 and the other kind −1.

## Spotting it in a problem

**Words to look for:** **subarray** or **substring**, together with **sum equals k**, **sum divisible by k**, **equal number of** two things, or **balanced**.

**The strongest single sign** is negative numbers or zeros in a subarray-sum problem, because they rule out the sliding window.

**When the window is better.** If every number is positive and the question is about "at most" or "at least", the sliding window of lesson 7.2 also works, and it uses O(1)
memory. So it is the better choice there.

## Worked problems

### LeetCode 560 · Subarray Sum Equals K (Medium)

Count the contiguous subarrays of `nums` whose sum is exactly `k`. The numbers can be negative.

This is the problem that the lesson was built around, and the solution is the code above. What is worth practising is the explanation, because interviewers often ask
*why* a sliding window does not work here.

Take `nums = [1, -1, 1]` and k = 1:

1. The window `[1]` is valid.
2. Adding −1 makes the sum 0, which is too small. So a window algorithm would grow the window.
3. Adding 1 gives `[1, -1, 1]`, with sum 1, which is valid again.

With negative numbers, sums do not move in one direction as the window grows. So there is no safe rule for when to shrink. The prefix-sum method never has to make that
decision. It looks at every end position once, and asks about all possible starts with one lookup.

**Cost.** O(n) time and O(n) extra memory.

The tests compare the function with a brute force that adds up every subarray.

### LeetCode 525 · Contiguous Array (Medium)

Given a list `nums` of 0s and 1s, return the length of the longest subarray with as many 0s as 1s. For `[0, 1, 0]`, the answer is 2.

**Step 1: recode.** Count each 0 as −1. Now a subarray has as many 0s as 1s exactly when its recoded sum is 0. That means that the prefix sums at its two ends are equal.

**Step 2: the new question.** For each position, what is the earliest earlier position with the same running sum? A dict from running sum to its *first* position answers
that.

**Step 3: the starting value.** The dict starts as `{0: -1}`. It means "a running sum of 0 before position 0". With it, a balanced subarray that starts at position 0 is
measured correctly.

```python
--8<-- "dsa/worked/l08_2.py:lc525"
```

**The key detail:** record a running sum only the first time it appears. If we overwrote it with later positions, we would measure shorter subarrays and miss the longest
one.

**Cost.** One pass: O(n) time, and O(n) extra memory for the dict.

The tests compare this with a brute force over all subarrays.

### LeetCode 974 · Subarray Sums Divisible by K (Medium)

Count the non-empty subarrays of `nums` whose sum is divisible by `k`. The numbers can be negative. For `[4, 5, 0, -2, -3, 1]` and k = 5, the answer is 7.

**The idea.** A subarray sum `prefix[j + 1] − prefix[i]` is divisible by k exactly when the two prefix sums leave the same remainder on division by k. So, instead of
counting earlier prefix sums equal to some target, we count earlier prefix sums with the *same remainder* as the current one.

The dict maps a remainder to the number of prefixes that had it. It starts as `{0: 1}`, for the empty prefix.

```python
--8<-- "dsa/worked/l08_2.py:lc974"
```

**There is one trap, and it is a language trap, not an algorithm trap.**

- In Python, `-2 % 5` is 3. So remainders are always between 0 and k − 1, and the method just works.
- In Java or C++, `-2 % 5` is −2. Then −2 and 3 would be treated as different remainders, even though they mean the same thing, and the count would be wrong. Published
  solutions in those languages add k and take the remainder again.

It is worth knowing, because an interviewer may ask about it.

**Cost.** The time is O(n). The dict holds at most k remainders, so the extra memory is O(min(n, k)).

## Mistakes people make

1. **Forgetting `seen[0] = 1`** (or `{0: -1}` in the "longest" version). This misses every subarray that starts at position 0.
2. **Recording the current prefix *before* the lookup.** When k is 0, this counts empty subarrays.
3. **Using a set instead of counts.** This counts too few when a prefix sum repeats.
4. **Overwriting the first position in the "longest" version.** This gives shorter answers.
5. **Using a sliding window for sums with negative numbers.** The answers look reasonable and are wrong.

## Practice

--8<-- "practice-8.2.md"

## Check yourself

??? question "Why is a sliding window wrong for 'subarrays summing to k' with negative numbers?"
    Shrinking the window can increase the sum (by removing a negative number), and growing it can decrease the sum. So there is no safe rule for moving the edges
    without missing answers.

??? question "For 'longest subarray with sum k', why store the first position of each prefix sum, not the last?"
    The subarray runs from just after the stored position to the current one. So the earliest position gives the longest subarray.

??? question "How would you find the longest substring with equally many vowels and consonants?"
    Count a vowel as +1 and a consonant as −1. Then find the longest range with sum 0, and store the first position of each running sum.

## Follow-ups interviewers ask

??? question "Why must the map start with {0: 1}?"
    It stands for the empty prefix before the list starts. Without it, subarrays that begin at index 0 are never counted.

??? question "How do you return the longest such subarray instead of the count?"
    Store the first index where each prefix sum appears, not a count. When the same target is found later, the distance between the two indices is a possible length.

??? question "Why take the remainder carefully in Subarray Sums Divisible by K?"
    In Python, % with a positive k is never negative, so the remainders already line up. In Java or C++, a negative sum gives a negative remainder, and you must add k
    to fix it.
<div class="done-box" data-lesson="8.2"></div>
