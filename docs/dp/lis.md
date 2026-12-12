# 28.3 Longest increasing subsequence

*Core · about 60 minutes · builds on [12.2](../core/bounds.md), [27.3](dp-1d.md)*

Given a list of numbers, what is the longest run of them that keeps going up? The numbers must be taken in order, but not necessarily next to each other. In
`[10, 9, 2, 5, 3, 7, 101, 18]`, one answer is `2, 3, 7, 18`, of length 4. That is the *longest increasing subsequence* (LIS).

It is a small problem with a surprisingly rich story:

- a simple O(n²) dynamic programming solution;
- a clever O(n log n) solution that combines a greedy idea with binary search;
- a set of relatives, from counting the longest subsequences to nesting envelopes, that use one or the other.

**It is also a good lesson in choosing the state.** The obvious state, "the longest increasing subsequence of the first i numbers", does not lead anywhere. It forgets the one fact that you need
to extend a subsequence: what its last value is. The state that works fixes the end.

## The O(n²) DP

Let `ending[i]` be the length of the longest increasing subsequence that *ends exactly at position i*. Such a subsequence is one of two things:

- `nums[i]` on its own; or
- an extension of the best subsequence that ends at some earlier position j whose value is smaller.

So look back over every earlier j:

```python
--8<-- "dsa/u26_greedy_dp.py:lis-n2"
```

**The answer is the largest `ending[i]` over all i,** because the best subsequence can end anywhere.

**Cost.** There are n states, and each looks back over up to n earlier positions. So the time is **O(n²)**.

Fixing the state to "ends at i" is what makes the recurrence possible. Then we know the last value of every subsequence that we might extend.

## The O(n log n) idea: keep the smallest possible tails

Here is a different way to think about it. As you read the numbers, keep, for each length k, the *smallest last value* of any increasing subsequence of that length seen so far. Call that list
`tails`.

**Why the smallest?** A subsequence that ends in a smaller value is always at least as useful as one of the same length that ends in a larger value. Anything that can extend the second can extend
the first.

**`tails` is always increasing.** So when a new value x arrives, binary search (lesson 12.2) finds where it fits:

- **x is larger than every tail:** it extends the longest subsequence so far. Append it.
- **Otherwise:** it gives some length a smaller ending. Replace the first tail that is at least x.

```python
--8<-- "dsa/u26_greedy_dp.py:lis-fast"
```

```pycon
>>> from bisect import bisect_left
>>> tails = []
>>> for x in [10, 9, 2, 5, 3, 7, 101, 18]:
...     k = bisect_left(tails, x)
...     tails[k:k + 1] = [x]
...     print(x, tails)
...
10 [10]
9 [9]
2 [2]
5 [2, 5]
3 [2, 3]
7 [2, 3, 7]
101 [2, 3, 7, 101]
18 [2, 3, 7, 18]
```

The length of `tails` is the answer: 4.

**Be careful with one thing:** `tails` itself is *not* always a real subsequence of the input. Only its length means anything. (Recovering an actual subsequence needs extra bookkeeping: for each
value, remember which value came before it.)

**`bisect_left` or `bisect_right`?**

- `bisect_left` gives strictly increasing subsequences.
- `bisect_right` would allow equal neighbours, for non-decreasing ones.

**Cost.** Each value costs one binary search. So the total is **O(n log n)**.

Both versions are checked against brute force over all subsequences, and against TheAlgorithms' implementation.

## The kinds of LIS problems

**Length.** The plain problem, with either method.

**Counting.** How many longest increasing subsequences are there? The O(n²) DP extends naturally, by keeping a count next to each length. Number of Longest Increasing Subsequence, below.

**Two dimensions.** Nesting boxes or envelopes; stacking people by height and weight. Sort by one dimension. Then find the LIS of the other, with a careful tie rule. Russian Doll Envelopes, below.

**Disguised.**

- The minimum number of deletions to make a list sorted is n minus the LIS.
- The longest chain of pairs, where each pair's first value is more than the previous pair's second, is an LIS after sorting (or a greedy problem).
- The LCS of a list with its sorted copy is its longest non-decreasing subsequence. That connects this lesson to lesson 28.1.

## Spotting it in a problem

**Look for:** "**longest increasing**", "**longest chain**", "**nest**", "**stack**", or "**fewest deletions to make it sorted**", and pairs that must increase in both coordinates.

**Choose the method by n:**

- up to 2,500: O(n²) is fine;
- 10⁵: you need the O(n log n) method.

## Worked problems

### LeetCode 300 · Longest Increasing Subsequence (Medium)

This is the lesson's problem. The follow-up asks for O(n log n), which is the tails method.

In an interview:

1. Explain the O(n²) DP first, with its "ends at i" state.
2. Then explain the improvement: keep the smallest tail for each length. That makes the tails increasing, so you can search them.

The tests compare the function with checking every subsequence.

### LeetCode 673 · Number of Longest Increasing Subsequence (Medium)

Return how many longest increasing subsequences there are, counting different sets of positions separately. For `[1,3,5,4,7]`, there are 2: `1,3,4,7` and `1,3,5,7`.

**The tails method throws away too much information to count.** So go back to the O(n²) DP, and carry a second number for each position:

- `length[i]` is, as before, the longest increasing subsequence that ends at i;
- `count[i]` is how many such subsequences of that length end at i.

When an earlier j with a smaller value is considered:

- **It gives a *longer* length:** the count resets to `count[j]`. Every best subsequence that ends at j becomes a new best that ends at i.
- **It gives the *same* length:** its subsequences are additional ways. So the counts add.

```python
--8<-- "dsa/worked/l28_3.py:lc673"
```

**The answer** adds up the counts of every position that reaches the overall longest length.

**Cost.** O(n²) time and O(n) memory.

The tests compare it with listing every increasing subsequence, and counting the longest ones.

### LeetCode 354 · Russian Doll Envelopes (Hard)

Each envelope has a width and a height. One fits inside another if both its width and its height are strictly smaller. What is the largest number of envelopes that you can nest, one inside the next?

**Sort the envelopes by width.** Then any nested chain is a subsequence of this order whose heights strictly increase. So the answer is an LIS of the heights.

**But there is a trap with equal widths.** Two envelopes with the same width cannot nest. Yet if they were sorted with the shorter one first, the LIS could choose both.

**The fix is a tie rule:** for equal widths, sort by height *descending*. Then, within a group of equal widths, the heights go down. So an increasing subsequence can take at most one envelope from each
group.

```python
--8<-- "dsa/worked/l28_3.py:lc354"
```

**Cost.** Sorting is O(n log n), and the tails method on the heights is O(n log n). So the whole thing is O(n log n). The O(n²) DP would be too slow for 10⁵ envelopes.

The descending-height tie rule is the whole difficulty of this problem.

The tests compare the function with trying every ordering of small sets of envelopes.

## Mistakes people make

1. **Using the state "LIS of the first i numbers".** It leads nowhere, because it forgets the last value.
2. **Treating `tails` as an actual subsequence.** It gives wrong answers when one is asked for.
3. **Using `bisect_right` when the problem wants strictly increasing.** It allows equal values.
4. **In the counting version, adding counts when a longer length is found, instead of resetting.** It counts too many.
5. **In two-dimensional problems, sorting ties by ascending height.** It lets two envelopes of equal width nest.

## Practice

--8<-- "practice-28.3.md"

## Check yourself

??? question "Why may a smaller tail replace a larger one for the same length?"
    Any value that could extend the subsequence with the larger tail can also extend the one with the smaller tail. So keeping the smaller one never loses options.

??? question "Why is the state 'ends at i' rather than 'within the first i numbers'?"
    To extend a subsequence, you need to know its last value. 'Ends at i' fixes it to `nums[i]`.

??? question "In Russian Doll Envelopes, why sort equal widths by height descending?"
    So that an increasing run of heights can include at most one envelope of each width, because equal widths cannot nest.

## Follow-ups interviewers ask

??? question "Why is the tails list in the O(n log n) method not itself an increasing subsequence of the input?"
    tails[k] is only the smallest possible ending value of an increasing subsequence of length k + 1. Different entries can come from different subsequences. So its length
    is correct, but its contents may not be a real answer.

??? question "How do you recover an actual LIS in O(n log n)?"
    Store, for each element, the index of the previous element in its chain when it is placed, plus the index stored at each tails position. Walk back from the last tail.

??? question "Russian Doll Envelopes: why sort equal widths by height descending?"
    So that two envelopes with the same width cannot both be used in an increasing run of heights, because one cannot fit inside the other.
<div class="done-box" data-lesson="28.3"></div>
