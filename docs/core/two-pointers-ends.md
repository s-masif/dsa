# 6.1 Two pointers from both ends

*Core · about 60 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [4.1](arrays.md), [5.1](hash-maps.md)*

Suppose a friend hands you a printed list of prices, sorted from cheapest to most expensive, and asks whether any two
of them add up to exactly 50. You wouldn't try every pair. You'd probably glance at the cheapest and the most
expensive, add them, and then nudge one end inwards depending on whether the total came out too high or too low.
Without naming it, you'd be using the technique of this lesson.

In lesson 5.1 we solved the same question with a hash map. That works on any list, sorted or not, and takes O(n)
time, but it also needs O(n) extra memory for the map, and it ignores something valuable. When a list is sorted, every
comparison tells you which direction to look next. Two pointers from both ends is the way to use that information:
one index starts at the left end, one at the right, and every step moves one of them inwards for a reason you can
state out loud.

By the end of this lesson you should be able to solve pair problems on sorted data in one pass with no extra memory,
recognise the other problems that use the same "both ends" shape, and explain why the method never skips an answer.
That last part matters most. In an interview, "move the smaller one" without the reason sounds like a memorised trick.

## The idea, on paper

Take the sorted list `[1, 3, 4, 6, 8, 11]` and the target 10. Put your left finger on 1 and your right finger on 11.

The sum is 12, which is too large. Now think about the 11. It's paired with the smallest number still in play, and
even that pair is too big. Any other partner for 11 would be at least as large as 1, so every pair that uses 11 is too
big as well. The 11 can't be part of any answer, so we drop it and move the right finger to 8.

Now 1 + 8 = 9, too small. This time it's the 1 that's hopeless: it's paired with the largest number still in play and
still falls short, so no partner can rescue it. Drop it and move the left finger to 3. Then 3 + 8 = 11 is too large,
so drop the 8; and 3 + 6 = 9 is too small, so drop the 3. Finally 4 + 6 = 10, and we're done.

Every step threw away one number for good, with a reason. A list of n numbers can only lose n − 1 numbers before the
fingers meet, so the whole search takes at most n − 1 steps. Step through the same idea below.

<div class="stepper" data-trace="pair-sum"></div>

Here is the code. It's short, and every line matches one sentence of the walk-through above.

```python
--8<-- "dsa/u06_two_pointers.py:pair-sum"
```

## Why it never misses an answer

The argument is worth learning properly, because the same shape of argument justifies every variant in this lesson.
We keep one promise, an *invariant* in the sense of lesson 3.3: if an answer pair exists, both of its positions lie
between `left` and `right`, inclusive.

At the start the promise holds trivially, because `left` and `right` cover the whole list. Now suppose it holds before
a step and the sum is too small, so we drop `left`. Any pair that uses position `left` has its partner somewhere in
the current range, and every value in that range is at most `nums[right]`, because the list is sorted. So the sum of
that pair is at most the sum we just computed, which was already too small. No answer uses `left`, and dropping it
keeps the promise. The "too large" case is the mirror image. Finally, if the fingers meet without finding a match, the
range holds fewer than two positions, so by the promise there is no answer anywhere.

Each step moves one pointer by one place, so the loop runs at most n − 1 times. That gives **O(n) time and O(1)
extra memory**. If the input isn't sorted, you can sort it first, but that costs O(n log n) and loses the original
positions, which matters when the question asks for indices. In that case the hash map from lesson 5.1 is the better
tool.

## The kinds of "both ends" problems

Once you've seen the pair-sum search, you'll start noticing the same two-finger shape in problems that look quite
different. They fall into a few families, and it helps to know which family you're in, because the rule for moving
the pointers is different in each one.

### Converging on a sum

This is the family we just studied. The data is sorted, the condition is a sum (or a difference) compared with a
target, and the comparison tells you which pointer to move. The classic examples are pair sum on a sorted list and
its bigger relatives, 3Sum and 4Sum, where you fix one or two values with an outer loop and run the pair search on the
rest.

3Sum is worth seeing now, because it shows how the pair search becomes a building block. To find all distinct triples
that sum to zero, sort the list, fix the first value `nums[i]`, and look for a pair to its right that sums to
`-nums[i]`. That's n pair searches of O(n) each, so O(n²) in total, against O(n³) for trying every triple.

```python
--8<-- "dsa/u06_two_pointers.py:three-sum"
```

The two `skip` steps are what keep the answer free of repeats. If the same first value appears twice in a row, the
second copy would find exactly the same triples again, so we skip it. After a match, the same is true for a repeated
second value. Getting the order right is the fiddly part: we only skip *after* recording a match, otherwise a triple
like `[-1, -1, 2]` would be lost. We checked this function against a brute force over every triple on 1,500 random
lists, including the all-zeros case.

### Comparing mirror positions

The second family doesn't care about sums at all. It compares the element at the front with the element at the back,
then the second with the second-to-last, and so on. Checking a palindrome is the standard example. Reversing a list in
place is another: swap the two ends, move both pointers inwards, repeat until they meet.

In this family both pointers move together after every step, because each position has exactly one mirror partner. The
version below also skips characters that don't count, such as spaces and punctuation, which is the usual twist in
interview questions.

```python
--8<-- "dsa/u06_two_pointers.py:palindrome"
```

### Throwing away the side that can't win

The third family is the most surprising one. The data is *not* sorted, and yet two pointers still work, because each
comparison proves that one of the two ends can never be part of a better answer. The standard example is Container
With Most Water: given the heights of vertical lines, choose two that, together with the floor, hold the most water.
The amount of water is the distance between the lines times the shorter of the two heights.

```python
--8<-- "dsa/u06_two_pointers.py:max-area"
```

??? question "Try it first: why is it safe to move the shorter line inwards?"
    Say `heights[left]` is the shorter one. Every other container that uses `left` has its partner closer than
    `right`, so it is narrower, and its height is still capped by `heights[left]`. Its area can't beat the one we just
    measured. The shorter line has already had its best possible container, so we can discard it.

The moving rule here comes from an argument about the best answer, not from sorted order. That's why these problems
feel like a trick until you see the argument, and why you should always be ready to give it.

### Partitioning in place

The last family uses two pointers from both ends to split a list into two groups without extra memory: everything
smaller than a pivot to the left, everything larger to the right. The left pointer walks right until it finds
something that belongs on the right, the right pointer walks left until it finds something that belongs on the left,
and the two swap. You'll meet this in full in quicksort (lesson 15.3), where it does the heavy lifting.

## Spotting it in a problem

The strongest signal is a **sorted** input together with a question about a **pair**: a pair with a given sum, the
closest sum, the number of pairs below a limit. If the input isn't sorted but sorting it wouldn't lose anything you
need (the question asks for values, not original positions), the same signal applies after sorting.

The second signal is anything that compares **the two ends** of a sequence: palindromes, reversing, checking symmetry.
The third is a request for **O(1) extra memory** on a problem where a hash map would be the obvious answer; that's
often the interviewer nudging you towards two pointers.

Be careful with look-alikes. If the question asks for a contiguous stretch of the list (a subarray or substring)
rather than a pair, you probably want the same-direction pointers of the next lesson or a sliding window (lesson 7).
And the converging-sum method only works when the condition behaves *monotonically*: "too small" must mean "move the
left pointer up". With negative numbers and products, or with an unsorted list, that guarantee can disappear.

## Worked problems

Each of the three problems below is one of the practice problems for this lesson. Try each one for ten minutes on your
own before reading the solution.

### LeetCode 167 · Two Sum II – Input Array Is Sorted (Medium)

The problem gives you a sorted list called `numbers` and a `target`, and asks for the positions of the two numbers that
add up to the target. It promises exactly one answer, says you may not use the same element twice, and counts
positions from 1 rather than 0. It also asks for constant extra space, which rules out the hash map.

This is the pair-sum search from the start of the lesson, almost word for word. The only change is in what we return:
because the problem counts from 1, we add 1 to both indices. That's a small detail, but forgetting it is the most
common way to fail this problem on the first submission.

```python
--8<-- "dsa/worked/l06_1.py:lc167"
```

The loop runs at most n − 1 times, so the solution takes O(n) time and O(1) extra space. Note the condition
`left < right` rather than `left <= right`. With `<=`, the last step would compare an element with itself, which the
problem forbids.

### LeetCode 680 · Valid Palindrome II (Easy)

You're given a string `s` and asked whether it can become a palindrome after deleting **at most one** character. For
example, `"abca"` can (delete the `b` or the `c`), but `"abc"` can't.

The first idea most people have is to try deleting each character in turn and check whether what's left is a
palindrome. That's correct, but each check costs O(n) and there are n characters to try, so it's O(n²). With strings of
up to 100,000 characters, that's far too slow.

The better idea starts with the ordinary palindrome check. Walk inwards from both ends while the characters match.
Nothing has to be deleted as long as they match. The interesting moment is the first mismatch, at positions `left` and
`right`. If we delete a character strictly between them, `s[left]` and `s[right]` still face each other in the shorter
string, and they're still different, so that can't help. So the deletion has to remove `s[left]` or `s[right]`. There's
one more case to think about: deleting a character further out, in the part that already matched. That only works when
the character sits in a run of equal letters that reaches `s[left]`, and then deleting it gives exactly the same string
as deleting `s[left]`. So we only need to try two options, each with an ordinary palindrome check on what remains.

```python
--8<-- "dsa/worked/l06_1.py:lc680"
```

The outer walk and the one extra check together look at each character at most a couple of times, so the time is O(n)
and the extra memory is O(1), because we compare positions in place instead of building new strings. The tests check
this function against the slow "try every deletion" version on thousands of random strings.

### LeetCode 42 · Trapping Rain Water (Hard)

You're given a list `height` describing bars of width 1. After it rains, water collects between the bars. How much
water is trapped? For `[0,1,0,2,1,0,1,3,2,1,2,1]` the answer is 6.

Start with a single position. The water above bar `i` rises to the level of the *lower* of two walls: the tallest bar
to its left and the tallest bar to its right, counting bar `i` itself. Whatever is above `height[i]` up to that level is
water. So the water at `i` is `min(tallest on the left, tallest on the right) − height[i]`.

The first solution that comes to mind computes both tallest values by scanning for each position. That's O(n²). A
common improvement stores "tallest so far from the left" and "tallest so far from the right" in two extra lists, which
brings the time down to O(n) but uses O(n) memory. Two pointers do it with O(1) memory.

Here is the key observation. Keep a pointer at each end, and keep the tallest bar seen so far from each side. Suppose
`height[left] < height[right]`. Then the water level at `left` is decided by the left side alone. Why? The right side
contains a bar at least as tall as everything the left pointer has walked past, because the left pointer only moves
while it's standing on the shorter bar. So the "tallest on the right" for position `left` is at least `left_max`, which
means the minimum in the formula is `left_max`, and we can add `left_max − height[left]` straight away and move on.
The other case is the mirror image.

```python
--8<-- "dsa/worked/l06_1.py:lc42"
```

Each step moves one pointer, so it's O(n) time with O(1) extra memory. Notice that `left_max` is updated *before* the
water is added. If the current bar is the tallest so far, the water added is zero, which is right: a bar can't hold
water above itself on its own. The tests compare this function with the direct "min of the two tallest walls" formula
on random inputs.

## Mistakes people make

The most common mistake is using converging pointers for a pair sum on an **unsorted** list. The method silently gives
wrong answers, because "too small, move left" no longer means anything. Either sort first, if positions don't matter,
or use a hash map.

The second is writing `while left <= right` in a pair search, which lets an element pair with itself. The third
appears when collecting *all* answers: after a match, you must move both pointers (or at least one), or the loop
never ends. The fourth is the duplicate handling in 3Sum: skipping repeated values before recording the first match
loses triples like `[-1, -1, 2]`.

## Practice

--8<-- "practice-6.1.md"

## Check yourself

??? question "In the pair-sum loop, why can `nums[left]` be discarded when the sum is too small?"
    It was paired with the largest value still in range, and the sum was still too small. Any other partner is no
    larger, so every pair using it would also be too small.

??? question "What's the time of 3Sum with sorting and two pointers, and where does each part come from?"
    O(n²). Sorting costs O(n log n). Then, for each of the n choices of first value, the pair search costs O(n).

??? question "Container With Most Water isn't sorted. Why do two pointers still work?"
    Because each step proves that the shorter line can't be part of a better container: every other container using
    it is narrower and no taller. The pointer move comes from that argument, not from sorted order.

??? question "In Trapping Rain Water, why may we finalise the water at `left` when `height[left] < height[right]`?"
    Somewhere at or to the right of `right` there is a bar at least as tall as `left_max`, so the lower of the two
    walls for position `left` is `left_max` itself.

## Follow-ups interviewers ask

??? question "How do you avoid duplicate triples in 3Sum without a set?"
    Sort first. Skip a fixed value if it equals the previous one, and after recording a triple, move both pointers past any equal values. Then each
    distinct triple is found exactly once.

??? question "Why is moving the shorter line correct in Container With Most Water?"
    The area with the shorter line is limited by its height, and moving the taller line inward can only shrink the width while the height stays capped. So
    no pair using the shorter line can beat the current one, and it's safe to discard it.

??? question "Can Trapping Rain Water be done in O(1) extra memory?"
    Yes, with two pointers: keep the highest bar seen from the left and from the right, and always move the side with the lower maximum, because its water
    level is already decided.
<div class="done-box" data-lesson="6.1"></div>
