# 6.1 Two pointers from both ends

*Core · about 60 minutes · builds on [3.3](../foundations/invariants-and-induction.md), [4.1](arrays.md), [5.1](hash-maps.md)*

A friend gives you a printed list of prices, sorted from the cheapest to the most expensive. They ask: do any two of these prices add up to
exactly 50? You would not try every pair. You would probably look at the cheapest and the most expensive, add them, and then move one end inwards,
depending on whether the total was too high or too low. Without a name for it, you would be using the technique of this lesson.

In lesson 5.1 we solved the same question with a hash map. That works on any list, sorted or not, and takes O(n) time. But it has two
disadvantages:

- it needs O(n) extra memory for the map;
- it ignores useful information. When a list is sorted, every comparison tells you which direction to look next.

*Two pointers from both ends* uses that information. One index (a *pointer*) starts at the left end, and one starts at the right end. Every step moves
one of them inwards, for a reason that you can say out loud.

At the end of this lesson, you should be able to:

- solve pair problems on sorted data in one pass, with no extra memory;
- recognise the other problems that use the same "both ends" shape;
- explain why the method never misses an answer.

The last point is the most important. In an interview, "move the smaller one" without the reason sounds like a trick that you memorised.

## The idea, on paper

Take the sorted list `[1, 3, 4, 6, 8, 11]` and the target 10. Put your left finger on 1 and your right finger on 11.

**First step.** The sum is 12, which is too large. Now think about the 11. It is paired with the *smallest* number still in play, and even that pair is too big.
Any other partner for 11 is at least as large as 1, so every pair that uses 11 is too big as well. So 11 cannot be part of any answer. We drop it and move the
right finger to 8.

**Second step.** 1 + 8 = 9, which is too small. This time the 1 has no chance: it is paired with the *largest* number still in play, and it still falls short.
No partner can help it. Drop it, and move the left finger to 3.

The rest of the search continues in the same way:

| left value | right value | sum | decision |
| --- | --- | --- | --- |
| 1 | 11 | 12 | too large: drop 11 |
| 1 | 8 | 9 | too small: drop 1 |
| 3 | 8 | 11 | too large: drop 8 |
| 3 | 6 | 9 | too small: drop 3 |
| 4 | 6 | 10 | found |

Every step removed one number for good, with a reason. A list of n numbers can lose only n − 1 numbers before the fingers meet. So the whole search takes at most
n − 1 steps. Step through the same idea below.

<div class="stepper" data-trace="pair-sum"></div>

Here is the code. It is short, and every line matches one sentence of the walk-through above.

```python
--8<-- "dsa/u06_two_pointers.py:pair-sum"
```

What each important line does:

- `left, right = 0, len(nums) - 1`: one finger on each end.
- `while left < right`: stop when the fingers meet, because a pair needs two different positions.
- `if total < target: left += 1`: `nums[left]` is too small even with the largest partner, so drop it.
- `else: right -= 1`: `nums[right]` is too large even with the smallest partner, so drop it.

## Why it never misses an answer

Learn this argument properly. The same shape of argument justifies every variant in this lesson.

We keep one promise, an *invariant* in the sense of lesson 3.3:

> If an answer pair exists, both of its positions are between `left` and `right`, inclusive.

**Start.** `left` and `right` cover the whole list, so the promise is true.

**Keep.** Suppose that the promise is true before a step, and the sum is too small, so we drop `left`. Think about any pair that uses position `left`:

1. Its partner is somewhere in the current range.
2. The list is sorted, so every value in that range is at most `nums[right]`.
3. So the sum of that pair is at most the sum that we just calculated, which was already too small.

So no answer uses `left`, and dropping it keeps the promise. The "too large" case is the mirror image.

**Finish.** If the fingers meet without a match, the range holds fewer than two positions. By the promise, there is no answer anywhere.

**Cost.** Each step moves one pointer by one place, so the loop runs at most n − 1 times. That gives **O(n) time and O(1) extra memory**.

**If the input is not sorted.** You can sort it first, but that costs O(n log n), and it loses the original positions. That is a problem when the question asks for
indices. In that case, the hash map from lesson 5.1 is the better tool.

## The kinds of "both ends" problems

When you have seen the pair-sum search, you will start to notice the same two-finger shape in problems that look quite different. They fall into a few families.
It helps to know which family you are in, because the rule for moving the pointers is different in each one.

### Converging on a sum

This is the family that we just studied:

- the data is sorted;
- the condition is a sum (or a difference) compared with a target;
- the comparison tells you which pointer to move.

The classic examples are pair sum on a sorted list, and its bigger relatives 3Sum and 4Sum. For those, you fix one or two values with an outer loop, and run the
pair search on the rest.

**3Sum shows how the pair search becomes a building block.** The task: find all different triples that sum to zero. The method:

1. Sort the list.
2. Fix the first value `nums[i]`.
3. Look for a pair to the right of `i` that sums to `-nums[i]`.

That is n pair searches of O(n) each, so O(n²) in total. Trying every triple would be O(n³).

```python
--8<-- "dsa/u06_two_pointers.py:three-sum"
```

**The two "skip" steps keep repeats out of the answer:**

- If the same first value appears twice in a row, the second copy would find exactly the same triples again. So we skip it.
- After a match, the same is true for a repeated second value. So we skip it too.

The order of these steps is the tricky part. We skip the repeated second values only *after* we record a match. If we skipped them before, a triple like
`[-1, -1, 2]` would be lost.

We checked this function against a brute force over every triple, on 1,500 random lists, including the case where all values are zero.

### Comparing mirror positions

The second family does not care about sums at all. It compares the element at the front with the element at the back, then the second with the second-to-last,
and so on.

- Checking a *palindrome* (a string that reads the same backwards) is the standard example.
- Reversing a list in place is another: swap the two ends, move both pointers inwards, and repeat until they meet.

In this family, both pointers move together after every step, because each position has exactly one mirror partner.

The version below also skips characters that do not count, such as spaces and punctuation. That is the usual twist in interview questions.

```python
--8<-- "dsa/u06_two_pointers.py:palindrome"
```

### Throwing away the side that can't win

The third family is the most surprising. The data is *not* sorted, but two pointers still work. They work because each comparison proves that one of the two ends can
never be part of a better answer.

The standard example is *Container With Most Water*. You get the heights of vertical lines. Choose two lines that, together with the floor, hold the most water. The
amount of water is:

> (distance between the two lines) × (height of the shorter line)

```python
--8<-- "dsa/u06_two_pointers.py:max-area"
```

??? question "Try it first: why is it safe to move the shorter line inwards?"
    Say that `heights[left]` is the shorter one. Every other container that uses `left` has its partner closer than `right`, so it is narrower. Its height is still
    limited by `heights[left]`. So its area cannot be larger than the area that we just measured. The shorter line has already had its best possible container, and we
    can discard it.

Here, the rule for moving comes from an argument about the best answer, not from sorted order. That is why these problems seem like a trick until you see the argument,
and why you should always be ready to give it.

### Partitioning in place

The last family uses two pointers from both ends to split a list into two groups, without extra memory: everything smaller than a *pivot* value goes to the left, and
everything larger goes to the right. It works like this:

1. The left pointer walks right until it finds an item that belongs on the right.
2. The right pointer walks left until it finds an item that belongs on the left.
3. The two items swap places.
4. Repeat until the pointers meet.

You will see this in full in quicksort (lesson 15.3), where it does most of the work.

## Spotting it in a problem

**The strongest sign** is a **sorted** input together with a question about a **pair**: a pair with a given sum, the closest sum, the number of pairs below a limit. If
the input is not sorted, but sorting would not lose anything that you need (the question asks for values, not original positions), the same sign applies after sorting.

**The second sign** is anything that compares **the two ends** of a sequence: palindromes, reversing, checking symmetry.

**The third sign** is a request for **O(1) extra memory** in a problem where a hash map would be the obvious answer. Often that is the interviewer pushing you towards two
pointers.

**Be careful with look-alikes:**

- If the question asks for a *contiguous* stretch of the list (a subarray or substring) and not a pair, you probably want the same-direction pointers of lesson 6.2, or a
  sliding window (lessons 7.1 and 7.2).
- The converging-sum method only works when the condition is *monotonic*: "too small" must mean "move the left pointer up". With negative numbers and products, or with an
  unsorted list, that guarantee can disappear.

## Worked problems

Each of the three problems below is in this lesson's practice list. Try each one for ten minutes on your own before you read the solution.

### LeetCode 167 · Two Sum II – Input Array Is Sorted (Medium)

You get a sorted list called `numbers` and a `target`. Return the positions of the two numbers that add up to the target. The problem:

- promises exactly one answer;
- says that you may not use the same element twice;
- counts positions from 1, not from 0;
- asks for constant extra space, so the hash map is not allowed.

This is the pair-sum search from the start of the lesson, almost word for word. The only change is the return value: the problem counts from 1, so we add 1 to both
indices. That is a small detail, but forgetting it is the most common way to fail this problem on the first submission.

```python
--8<-- "dsa/worked/l06_1.py:lc167"
```

**Cost.** The loop runs at most n − 1 times. So the solution takes O(n) time and O(1) extra space.

Note the condition `left < right`, not `left <= right`. With `<=`, the last step would compare an element with itself, which the problem forbids.

### LeetCode 680 · Valid Palindrome II (Easy)

You get a string `s`. Can it become a palindrome if you delete **at most one** character? For example, `"abca"` can (delete the `b` or the `c`), but `"abc"` cannot.

**The first idea** that most people have: try deleting each character in turn, and check whether what is left is a palindrome. That is correct, but each check costs O(n)
and there are n characters to try. So it is O(n²). With strings of up to 100,000 characters, that is much too slow.

**The better idea** starts with the normal palindrome check. Walk inwards from both ends while the characters match. Nothing has to be deleted while they match.

The important moment is the first mismatch, at positions `left` and `right`. Which character could we delete?

1. **A character strictly between them?** Then `s[left]` and `s[right]` still face each other in the shorter string, and they are still different. That cannot help.
2. **A character further out, in the part that already matched?** That only works when the character is in a run of equal letters that reaches `s[left]` (or `s[right]`).
   Then deleting it gives exactly the same string as deleting `s[left]` (or `s[right]`).
3. **So the deletion must remove `s[left]` or `s[right]`.**

So we need to try only two options. Each one is a normal palindrome check on what remains.

```python
--8<-- "dsa/worked/l06_1.py:lc680"
```

What each important line does:

- `is_palindrome(i, j)` checks the part `s[i..j]` in place, without building a new string.
- The main loop is the normal palindrome walk.
- At the first mismatch, `is_palindrome(left + 1, right)` tries deleting `s[left]`, and `is_palindrome(left, right - 1)` tries deleting `s[right]`.

**Cost.** The outer walk and the one extra check together look at each character at most a few times. So the time is O(n). The extra memory is O(1), because we compare
positions in place instead of building new strings.

The tests check this function against the slow "try every deletion" version on thousands of random strings.

### LeetCode 42 · Trapping Rain Water (Hard)

You get a list `height` that describes bars of width 1. After it rains, water collects between the bars. How much water is trapped? For `[0,1,0,2,1,0,1,3,2,1,2,1]`, the
answer is 6.

**Start with one position.** The water above bar `i` rises to the level of the *lower* of two walls:

- the tallest bar to its left;
- the tallest bar to its right.

(Both include bar `i` itself.) Everything above `height[i]`, up to that level, is water. So:

> water at `i` = min(tallest on the left, tallest on the right) − height[i]

**Three solutions, from slow to best:**

1. For each position, scan to find both tallest values. That is O(n²).
2. Store "tallest so far from the left" and "tallest so far from the right" in two extra lists. That brings the time down to O(n), but it uses O(n) memory.
3. Two pointers do it with O(1) memory.

**The key observation for two pointers.** Keep a pointer at each end, and keep the tallest bar seen so far from each side (`left_max` and `right_max`). Suppose
`height[left] < height[right]`. Then the water level at `left` depends only on the left side. Why?

1. The left pointer moves only while it stands on the shorter bar of the two.
2. So the right side has a bar that is at least as tall as everything that the left pointer has walked past.
3. So "tallest on the right" for position `left` is at least `left_max`.
4. So the minimum in the formula is `left_max`, and we can add `left_max − height[left]` immediately and move on.

The other case is the mirror image.

```python
--8<-- "dsa/worked/l06_1.py:lc42"
```

**Cost.** Each step moves one pointer, so it is O(n) time with O(1) extra memory.

Notice that `left_max` is updated *before* the water is added. If the current bar is the tallest so far, the water added is zero. That is correct: a bar cannot hold
water above itself on its own.

The tests compare this function with the direct "min of the two tallest walls" formula on random inputs.

## Mistakes people make

1. **Converging pointers for a pair sum on an *unsorted* list.** This is the most common mistake. The method gives wrong answers without any warning, because "too small,
   move left" no longer means anything. Either sort first (if the positions are not needed), or use a hash map.
2. **`while left <= right` in a pair search.** This lets an element pair with itself.
3. **Not moving the pointers after a match, when you collect *all* answers.** You must move both pointers (or at least one), or the loop never ends.
4. **The duplicate handling in 3Sum.** If you skip repeated values before you record the first match, you lose triples like `[-1, -1, 2]`.

## Practice

--8<-- "practice-6.1.md"

## Check yourself

??? question "In the pair-sum loop, why can `nums[left]` be discarded when the sum is too small?"
    It was paired with the largest value still in range, and the sum was still too small. Any other partner is not larger, so every pair that uses it would also be
    too small.

??? question "What's the time of 3Sum with sorting and two pointers, and where does each part come from?"
    O(n²). Sorting costs O(n log n). Then, for each of the n choices of the first value, the pair search costs O(n).

??? question "Container With Most Water isn't sorted. Why do two pointers still work?"
    Because each step proves that the shorter line cannot be part of a better container: every other container that uses it is narrower and not taller. The rule for
    moving the pointer comes from that argument, not from sorted order.

??? question "In Trapping Rain Water, why may we finalise the water at `left` when `height[left] < height[right]`?"
    Somewhere at or to the right of `right`, there is a bar at least as tall as `left_max`. So the lower of the two walls for position `left` is `left_max` itself.

## Follow-ups interviewers ask

??? question "How do you avoid duplicate triples in 3Sum without a set?"
    Sort first. Skip a fixed value if it equals the previous one. After you record a triple, move both pointers past any equal values. Then each different triple is
    found exactly once.

??? question "Why is moving the shorter line correct in Container With Most Water?"
    The area with the shorter line is limited by its height. Moving the taller line inwards can only make the width smaller, while the height stays limited. So no pair
    that uses the shorter line can be better than the current one, and it is safe to discard it.

??? question "Can Trapping Rain Water be done in O(1) extra memory?"
    Yes, with two pointers. Keep the highest bar seen from the left and from the right. Always move the side with the lower maximum, because its water level is already
    decided.
<div class="done-box" data-lesson="6.1"></div>
