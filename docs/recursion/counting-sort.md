# 15.4 Counting sort

*Core · about 35 minutes · builds on [5.2](../core/counting.md), [15.1](merge-sort.md)*

Merge sort and quicksort both work by comparing items with each other, and there is a well-known limit on that approach: any
sort that only learns about items by comparing pairs needs on the order of n log n comparisons in the worst case. That sounds
final, but it has a loophole. If you know something more about the items than how they compare, you can sometimes sort them
without comparing them at all.

Counting sort uses that loophole for whole numbers in a small range. Exam scores from 0 to 100, ages, letters of the alphabet,
colours numbered 0 to 2: for data like this, you can sort in O(n) time by counting how many times each value appears. It's a
simple idea, and you've already used it twice, once for anagrams in lesson 5.2 and once for "top k frequent" bucketing.

## The idea: count, then write out

If every value is a whole number from 0 to k, make a list of k + 1 counters. Walk through the input and add one to the counter
for each value. Then walk through the counters in order and write each value out as many times as it was counted.

```python
--8<-- "dsa/u15_sorting.py:counting-sort"
```

Try it on `[3, 1, 3, 0, 1, 3]` with k = 3. The counts are 1 zero, 2 ones, 0 twos and 3 threes, so the output is
`[0, 1, 1, 3, 3, 3]`. No two items were ever compared.

Counting takes O(n), walking the counters takes O(k), and writing the output takes O(n), so the total is **O(n + k) time and
O(k) extra memory**. That's excellent when k is not much bigger than n, like scores from 0 to 100 or lowercase letters. When the
values can be as large as 10⁹, the counter list would need a billion slots, and counting sort is useless.

### Why it beats the "n log n" limit

The n log n limit applies to sorts that learn about items *only* by comparing them. Counting sort never compares two items; it
uses each value directly as a *position* in the counter list. That's extra information about the items (that they are small
whole numbers), and extra information is what lets it go faster. The same is true of the hash map trick of lesson 5.1, which
uses a value to jump straight to a bucket.

## The kinds of counting-sort problems

### Sorting small whole numbers

The direct use. Any time values come from a small known range, counting sort is O(n). With very few distinct values, such as the
three colours of Sort Colors (lesson 6.2), counting and rewriting is the simplest correct answer, even if the problem then asks for
a one-pass method.

### Sorting by a custom order

If the order isn't the natural one but is given by the problem, counting still works: count, then write the values out in the
order the problem asks for. Relative Sort Array below is this kind.

### Counts that are bounded by n

Many problems don't sort values but count *things*, and a count is a whole number between 0 and n. That makes counts perfect for
counting-sort tricks: "top k frequent" puts values in buckets by count (lesson 5.2), and H-Index below puts papers in buckets by
citation count, capped at n. Whenever you're about to sort a list of counts, ask whether bucketing by count would do.

### Bucket sort and radix sort

Two relatives are worth knowing by name. *Bucket sort* spreads values into ranges (0–9, 10–19, …), sorts each small bucket, and
joins them; it's fast when values are spread evenly. *Radix sort* sorts whole numbers one digit at a time, starting from the least
significant digit, using a stable counting sort for each digit; it sorts n numbers of d digits in O(d·n). Both follow from the same
principle, and both are rarely needed in interviews.

## Spotting it in a problem

The signals are values that are **small whole numbers in a known range** (or can be mapped to one, like letters to 0–25), a
problem with **very few distinct values**, or a problem about **counts**, which are always between 0 and n. A constraint like
"0 ≤ values ≤ 1000" is a strong hint that counting is intended.

## Worked problems

### LeetCode 1122 · Relative Sort Array (Easy)

You get two lists. `arr2` has distinct values, all of which appear in `arr1`. Sort `arr1` so that the values in `arr2` come first,
in the same order as in `arr2`, and every other value comes after them, in increasing order. For `arr1 = [2,3,1,3,2,4,6,7,9,2,19]`
and `arr2 = [2,1,4,3,9,6]` the answer is `[2,2,2,1,4,3,3,9,6,7,19]`.

The values are promised to be between 0 and 1000, which is the counting-sort signal. Count every value in `arr1`. Then write out
each value of `arr2`, in `arr2`'s order, as many times as it was counted, and zero its counter. Finally walk the counters from 0
to 1000 and write out whatever is left, which is exactly the values not in `arr2`, in increasing order.

```python
--8<-- "dsa/worked/l15_4.py:lc1122"
```

The time is O(n + m + 1001) and the extra memory O(1001), a constant. The alternative is a custom sort key, as in lesson 13.1:
sort by (position in `arr2`, or "after all of them", then the value itself). That's O(n log n), works for any range of values, and
is what the tests compare against.

### LeetCode 274 · H-Index (Medium)

A researcher's h-index is the largest h such that they have at least h papers with at least h citations each. Given the citation
counts of their papers, return the h-index. For `[3,0,6,1,5]` it's 3: three papers have at least 3 citations, but there aren't four
papers with at least 4.

Sorting the citations in decreasing order and scanning works, in O(n log n). The counting idea does better. First notice that h can
never be more than n, the number of papers. So a paper with 1,000 citations is no more useful than one with n citations: both count as
"at least n". That means only the values 0 to n matter, and we can count papers by citation number, putting everything at n or above
into the last slot.

Then walk h downwards from n, keeping a running total of how many papers have *at least* h citations: at each step add the papers with
exactly h (or, in the last slot, at least n). The first h for which that total reaches h is the largest such h, which is the answer.

```python
--8<-- "dsa/worked/l15_4.py:lc274"
```

Both loops are O(n), so the time is O(n), with O(n) extra memory for the counts. Capping the citation counts at n is the trick that
turns an unbounded range into a small one, and it's worth remembering for other problems where only values up to n can matter. The
tests compare this function with trying every h directly.

## Mistakes people make

Using counting sort when the range is huge allocates an enormous list. Sizing the counter list as k instead of k + 1 drops the largest
value. Forgetting negative values breaks the indexing; shift every value by the minimum first. And in problems like H-Index,
forgetting to cap large counts at n makes the list as big as the largest citation count.

## Practice

--8<-- "practice-15.4.md"

## Check yourself

??? question "Sort 10⁶ whole numbers between 0 and 100. Counting sort or `sorted`?"
    Either works in practice, but counting sort is O(n + 100), linear, while `sorted` is O(n log n).

??? question "How would you counting-sort values between −50 and 50?"
    Add 50 to each value to map the range to 0..100, count, and subtract 50 again when writing the values out.

??? question "Why can the H-Index solution put every count above n into one slot?"
    The h-index is at most n, so any paper with n or more citations counts the same way for every possible h.

## Follow-ups interviewers ask

??? question "When is counting sort a bad idea?"
    When the range of values is much larger than the number of items, such as 10 values between 0 and 10⁹. The count list would be enormous.

??? question "Is counting sort stable?"
    The version that places items using prefix sums of the counts, walking the input from the end, is stable. That's what radix sort relies on.

??? question "How does radix sort use counting sort?"
    It sorts by one digit at a time, from the least significant to the most, with a stable counting sort for each digit.
<div class="done-box" data-lesson="15.4"></div>
