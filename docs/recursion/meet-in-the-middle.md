# 16.3 Meet in the middle

*Extended · about 45 minutes · builds on [12.2](../core/bounds.md), [16.1](backtracking-subsets.md)*

Lesson 16.1 listed every subset of a list. With n items, that is 2ⁿ subsets:

- for n = 20, about a million. That is fine.
- for n = 40, about a trillion. That is hopeless.

But some problems give exactly n ≤ 40, and seem to need every subset. The limit is the clue:

1. Split the items into two halves of 20.
2. Each half has only about a million subsets, which you can list.
3. Do not try every pair of a left subset and a right subset; that would be the trillion again. Instead, sort one side. Then, for each subset of the other side, *search* for its
   best partner.

That is 2 × 2²⁰ subsets, plus about 2²⁰ binary searches: a few million steps instead of a trillion.

This technique is called *meet in the middle*. It is rare in interviews, which is why this lesson is marked Extended. But it is the only reasonable answer when you see "n ≤ 40"
on a subset problem, and recognising it is most of the work.

## The idea: half the exponent, twice

Brute force costs 2ⁿ. Meet in the middle pays 2^(n/2) twice, plus the cost of combining.

Halving the exponent is much more powerful than halving the work: 2⁴⁰ is about 1.1 × 10¹², while 2²⁰ is about 1.05 × 10⁶.

**It works when two things are true:**

1. The answer for the whole list can be built from one choice in the left half and one choice in the right half.
2. The best partner for a left choice can be found quickly. Usually, that is because the condition is about a *sum*: "left sum + right sum close to the goal" becomes "right sum
   close to goal − left sum". That is a binary search in a sorted list (lesson 12.2).

**The first building block is listing all subset sums of a half.** You do not need recursion:

1. Start with the single sum 0.
2. For each item, keep every sum that you have, and add a copy with the item included.

Each item doubles the list.

```python
--8<-- "dsa/worked/l16_3.py:subset-sums"
```

Here it is on the half [3, −2, 5]:

<div class="stepper" data-trace="subset-sums"></div>

**Cost.** For 20 items, that is 2²⁰ ≈ 10⁶ sums, built in O(2^(n/2)) time. Combining then takes O(2^(n/2) · log 2^(n/2)) = O(2^(n/2) · n), with sorting and binary search.

## The kinds of meet-in-the-middle problems

**Closest sum.** Choose any subset to get a sum as close as possible to a goal. List both halves, sort the right one, and binary-search for goal − (left sum). Closest Subsequence
Sum, below.

**Equal split with a size rule.** Divide the items into two groups of a fixed size. Then you also need to know how many items each half contributes. So group the sums by count.
Partition Array Into Two Arrays to Minimize Sum Difference, below.

**Counting.** How many subsets have sum ≤ T? For each left sum s, count the right sums ≤ T − s with `bisect_right`, and add them up.

**The same split also appears outside subsets.** Suppose that you must count the ways to choose one number from each of four lists so that they add to 0:

1. Put all pair sums of the first two lists in a hash map.
2. Look up the negative of each pair sum of the last two lists.

That is O(n²) instead of O(n⁴).

## Spotting it in a problem

Look for **n between about 25 and 40**, together with a choice for each item (take it or not; left group or right group).

- Smaller n means plain backtracking is fine.
- Larger n, or sums that are small (say, up to 10⁴), usually means that a knapsack-style DP over sums (lesson 28.2) is better.

Meet in the middle is the answer when *both* the count and the values are too big for those.

## Worked problems

### LeetCode 1755 · Closest Subsequence Sum (Hard)

Given up to 40 integers, each between −10⁷ and 10⁷, and a goal, choose any subsequence (possibly empty) whose sum is as close as possible to the goal. Return the smallest
|sum − goal|.

The values are too large for a DP over sums, and 2⁴⁰ is too many subsets. So split.

For each left sum a, the right sum that we want is goal − a. In the sorted list of right sums, the closest ones are:

- the first one at or above that target;
- the one just before it.

```python
--8<-- "dsa/worked/l16_3.py:lc1755"
```

**What each important part does:**

- **The right sums go through `set` before sorting.** That removes repeated sums, and it can make the list much smaller.
- **The early exit when the distance reaches 0** is a free bonus.

**Cost.** About 2 × 10⁶ subset sums and 10⁶ binary searches. In Python, this takes well under a second on a 40-item list.

The tests replay the statement's three examples, and compare with trying every subset on random lists of up to 10 items.

### LeetCode 2035 · Partition Array Into Two Arrays to Minimize Sum Difference (Hard)

Split 2n numbers (n ≤ 15) into two arrays of exactly n numbers each, so that the difference between their sums is as small as possible.

**Change the question.** If the first array has sum S, the second has total − S, and the difference is |total − 2S|. So we want S as close as possible to total / 2, with exactly n
numbers chosen.

**Split.**

1. Split the list into its first n numbers and its last n numbers.
2. If the first array takes k numbers from the left half, it must take n − k from the right half.
3. So group each half's subset sums by how many items they use.
4. Only pair left sums that use k items with right sums that use n − k.

```python
--8<-- "dsa/worked/l16_3.py:lc2035"
```

**Cost.** Each half has 2¹⁵ = 32,768 subsets. For every k, each left sum does one binary search among the right sums of size n − k. That is about 2¹⁵ × 15 steps in total.

The tests replay the statement's examples, and compare with trying every way to choose n of the 2n numbers, for lists of up to 10.

## Mistakes people make

1. **Pairing everything with everything.** Listing both halves and then looping over all pairs is 2ⁿ again. The speed comes from sorting one side and searching it.
2. **Checking only one neighbour.** The closest right sum to a target can be just below it or just above it. Check both positions around `bisect_left`.
3. **Forgetting the size constraint.** In 2035, pairing a left sum with any right sum allows groups of the wrong size. Group the sums by count.
4. **Using it when the values are small.** If the sums are limited to, say, 10⁴, a subset-sum DP (lesson 28.2) is simpler and faster.

## Practice

--8<-- "practice-16.3.md"

## Check yourself

??? question "Roughly how many steps does brute force need for 40 items, and how many does meet in the middle need?"
    Brute force: 2⁴⁰ ≈ 1.1 × 10¹². Meet in the middle: about 2 × 2²⁰ ≈ 2 × 10⁶ subset sums, plus sorting and about 10⁶ binary searches. So a few tens of millions of
    basic steps at most.

??? question "For a left sum a and goal g, which right sums can be the best partner?"
    The smallest right sum that is ≥ g − a, and the largest that is < g − a: the two neighbours of the insertion point.

??? question "Why does 2035 group sums by the number of items used?"
    Each array must have exactly n items. So a left subset of k items can only pair with a right subset of n − k items.

## Follow-ups interviewers ask

??? question "What if they ask how many subsets have a sum of at most T?"
    For each left sum s, count the right sums ≤ T − s with `bisect_right` on the sorted right list, and add the counts. O(2^(n/2) · n).

??? question "Can you avoid the log factor?"
    Yes. Sort both lists, and sweep them with two pointers: one moving up the left list, and one moving down the right list, as in lesson 6.1. The sorting still costs
    O(2^(n/2) · n), but the combining step becomes linear.

??? question "What changes if n is 60?"
    2³⁰ ≈ 10⁹ for each half is too much memory and time. You would look for structure instead: small values (DP over sums), or a greedy or mathematical property of the
    problem.

<div class="done-box" data-lesson="16.3"></div>
