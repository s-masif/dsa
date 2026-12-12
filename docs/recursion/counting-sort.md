# 15.4 Counting sort

*Core · about 35 minutes · builds on [5.2](../core/counting.md), [15.1](merge-sort.md)*

Merge sort and quicksort both work by comparing items with each other. There is a well-known limit on that method:

> Any sort that only learns about items by comparing pairs needs about n log n comparisons in the worst case.

That sounds final, but it has a gap. If you know something more about the items than how they compare, you can sometimes sort them without comparing them at all.

*Counting sort* uses that gap for whole numbers in a small range: exam scores from 0 to 100, ages, letters of the alphabet, colours numbered 0 to 2. For data like
this, you can sort in O(n) time, by counting how many times each value appears.

It is a simple idea, and you have already used it twice in lesson 5.2: once for anagrams, and once for "top k frequent" bucketing.

## The idea: count, then write out

If every value is a whole number from 0 to k:

1. Make a list of k + 1 counters.
2. Walk through the input, and add one to the counter for each value.
3. Walk through the counters in order, and write each value out as many times as it was counted.

```python
--8<-- "dsa/u15_sorting.py:counting-sort"
```

Try it on `[3, 1, 3, 0, 1, 3]` with k = 3:

| value | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| count | 1 | 2 | 0 | 3 |

So the output is `[0, 1, 1, 3, 3, 3]`. No two items were ever compared.

**Cost.** Counting takes O(n), walking the counters takes O(k), and writing the output takes O(n). So the total is **O(n + k) time and O(k) extra memory**.

- That is excellent when k is not much bigger than n, like scores from 0 to 100, or lowercase letters.
- When the values can be as large as 10⁹, the counter list would need a billion places, and counting sort is useless.

### Why it beats the "n log n" limit

The n log n limit applies to sorts that learn about items *only* by comparing them. Counting sort never compares two items. It uses each value directly as a *position* in the
counter list.

That is extra information about the items (that they are small whole numbers). Extra information is what lets it go faster. The same is true of the hash map method of lesson
5.1, which uses a value to jump directly to a bucket.

## The kinds of counting-sort problems

### Sorting small whole numbers

The direct use. Any time values come from a small known range, counting sort is O(n).

With very few distinct values, such as the three colours of Sort Colors (lesson 6.2), counting and rewriting is the simplest correct answer, even if the problem then asks for a
one-pass method.

### Sorting by a custom order

Sometimes the order is not the natural one, but is given by the problem. Counting still works: count, then write the values out in the order that the problem asks for.
Relative Sort Array, below, is this kind.

### Counts that are bounded by n

Many problems do not sort values, but count *things*. A count is a whole number between 0 and n. That makes counts perfect for counting-sort methods:

- "top k frequent" puts values in buckets by count (lesson 5.2);
- H-Index, below, puts papers in buckets by citation count, capped at n.

Whenever you are about to sort a list of counts, ask whether bucketing by count would do.

### Bucket sort and radix sort

Two relatives are worth knowing by name:

- ***Bucket sort*** spreads values into ranges (0–9, 10–19, …), sorts each small bucket, and joins them. It is fast when the values are spread evenly.
- ***Radix sort*** sorts whole numbers one digit at a time, starting from the least significant digit. It uses a stable counting sort for each digit. It sorts n numbers of
  d digits in O(d·n).

Both come from the same principle, and both are rarely needed in interviews.

## Spotting it in a problem

**The signs are:**

- values that are **small whole numbers in a known range** (or that can be mapped to one, like letters to 0–25);
- a problem with **very few distinct values**;
- a problem about **counts**, which are always between 0 and n.

A limit like "0 ≤ values ≤ 1000" is a strong hint that counting is intended.

## Worked problems

### LeetCode 1122 · Relative Sort Array (Easy)

You get two lists. `arr2` has different values, and all of them appear in `arr1`. Sort `arr1` so that:

- the values in `arr2` come first, in the same order as in `arr2`;
- every other value comes after them, in increasing order.

For `arr1 = [2,3,1,3,2,4,6,7,9,2,19]` and `arr2 = [2,1,4,3,9,6]`, the answer is `[2,2,2,1,4,3,3,9,6,7,19]`.

**The values are promised to be between 0 and 1000.** That is the counting-sort sign.

1. Count every value in `arr1`.
2. Write out each value of `arr2`, in `arr2`'s order, as many times as it was counted. Then set its counter to zero.
3. Walk the counters from 0 to 1000, and write out whatever is left. That is exactly the values that are not in `arr2`, in increasing order.

```python
--8<-- "dsa/worked/l15_4.py:lc1122"
```

**Cost.** O(n + m + 1001) time, and O(1001) extra memory, which is a constant.

**The alternative** is a custom sort key, as in lesson 13.1: sort by (position in `arr2`, or "after all of them", then the value itself). That is O(n log n), and it works for
any range of values. It is what the tests compare against.

### LeetCode 274 · H-Index (Medium)

A researcher's *h-index* is the largest h such that they have at least h papers with at least h citations each. Given the citation counts of their papers, return the h-index.
For `[3,0,6,1,5]`, it is 3: three papers have at least 3 citations, but there are not four papers with at least 4.

Sorting the citations in decreasing order and scanning works, in O(n log n). The counting idea does better.

**First, notice that h can never be more than n,** the number of papers. So a paper with 1,000 citations is no more useful than one with n citations: both count as "at least
n". That means that only the values 0 to n matter. So we can count papers by citation number, and put everything at n or above into the last place.

**Then walk h downwards from n.** Keep a running total of how many papers have *at least* h citations:

1. At each step, add the papers with exactly h citations (or, in the last place, at least n).
2. The first h for which that total reaches h is the largest such h. That is the answer.

```python
--8<-- "dsa/worked/l15_4.py:lc274"
```

**Cost.** Both loops are O(n). So the time is O(n), with O(n) extra memory for the counts.

**Capping the citation counts at n** is the method that changes an unlimited range into a small one. Remember it for other problems where only values up to n can matter.

The tests compare this function with trying every h directly.

## Mistakes people make

1. **Using counting sort when the range is huge.** It makes an enormous list.
2. **Making the counter list of size k instead of k + 1.** It drops the largest value.
3. **Forgetting negative values.** They break the indexing. Shift every value by the minimum first.
4. **In problems like H-Index, forgetting to cap large counts at n.** The list becomes as big as the largest citation count.

## Practice

--8<-- "practice-15.4.md"

## Check yourself

??? question "Sort 10⁶ whole numbers between 0 and 100. Counting sort or `sorted`?"
    Either works in practice. But counting sort is O(n + 100), which is linear, while `sorted` is O(n log n).

??? question "How would you counting-sort values between −50 and 50?"
    Add 50 to each value to map the range to 0..100. Count. Then subtract 50 again when you write the values out.

??? question "Why can the H-Index solution put every count above n into one slot?"
    The h-index is at most n. So any paper with n or more citations counts in the same way for every possible h.

## Follow-ups interviewers ask

??? question "When is counting sort a bad idea?"
    When the range of values is much larger than the number of items, such as 10 values between 0 and 10⁹. The count list would be enormous.

??? question "Is counting sort stable?"
    The version that places items with prefix sums of the counts, walking the input from the end, is stable. Radix sort relies on that.

??? question "How does radix sort use counting sort?"
    It sorts by one digit at a time, from the least significant to the most significant, with a stable counting sort for each digit.
<div class="done-box" data-lesson="15.4"></div>
