# 13.1 Sorting as a tool and custom keys

*Core · about 45 minutes · builds on [5.2](counting.md), [6.1](two-pointers-ends.md), [12.1](binary-search.md)*

Many questions are hard to answer about a jumbled collection and easy to answer about an ordered one. Are any two of
these numbers close together? Do any two of these meetings overlap? Which values appear more than once? On scrambled
data, each question seems to require comparing every pair, which is O(n²). Sort first, and the answer usually comes from
a single walk through the sorted list, because the things you care about end up next to each other.

This lesson is about using sorting as a tool, without worrying yet about how sorting works inside; that comes in lessons
15.1 to 15.4. What matters here is knowing how to sort by exactly the order you want, using Python's `key` argument, what
"stable" sorting gives you, and how to recognise problems where an O(n log n) sort is the step that unlocks everything else.

## Sorting by a key

`sorted(items, key=f)` orders items by the value of `f(item)` instead of by the items themselves. The key function is
called once for each item, and the results are compared.

```pycon
>>> words = ["pear", "fig", "banana", "kiwi"]
>>> sorted(words, key=len)
['fig', 'pear', 'kiwi', 'banana']
>>> people = [("ana", 31), ("bo", 25), ("cy", 31)]
>>> sorted(people, key=lambda p: p[1])                 # by age
[('bo', 25), ('ana', 31), ('cy', 31)]
>>> sorted(people, key=lambda p: (-p[1], p[0]))        # age descending, then name
[('ana', 31), ('cy', 31), ('bo', 25)]
```

Three habits cover almost every custom order you'll need. Tuples as keys compare by their first element, then break ties
with the second, and so on, which is how you sort by several things at once. Putting a minus sign in front of a number
inside a tuple key sorts that part from largest to smallest while the other parts stay smallest first. (Strings can't be
negated; for those, sort twice or use `reverse=True`.) And remember the difference between the two sorting tools:
`list.sort()` sorts the list in place and returns `None`, while `sorted()` leaves the original alone and returns a new
list.

## Stability

Python's sort is *stable*: items whose keys are equal keep their original order relative to each other. In the `key=len`
example above, `'pear'` and `'kiwi'` have the same length, and `'pear'` stays first because it came first in the input.

Stability lets you sort by several criteria in separate passes, as long as you do the *least important* criterion first.
Each later pass reorders by its own key, and stability keeps the earlier order among ties:

```pycon
>>> rows = [("b", 2), ("a", 1), ("b", 1), ("a", 2)]
>>> rows.sort(key=lambda r: r[1])   # secondary key first
>>> rows.sort(key=lambda r: r[0])   # then primary key
>>> rows
[('a', 1), ('a', 2), ('b', 1), ('b', 2)]
```

A tuple key does the same job in one pass and is usually clearer, but the two-pass trick is handy when one of the
criteria needs `reverse=True` and can't be negated, such as strings in descending order.

## What sorting buys you

The reason to sort is what becomes easy afterwards. It's worth having these in mind as a list of options, because
spotting which one applies is usually the whole insight.

### Equal things become neighbours

After sorting, all copies of a value sit together. Finding duplicates, counting runs, or grouping equal items becomes a
single walk comparing each item with the one before it. (A hash map does the same in O(n) without sorting, as in lessons
5.1 and 5.2; sorting is the alternative when you also want the groups in order, or can't afford the extra memory.)

### Close things become neighbours

After sorting, the closest pair of values is always a pair of *neighbours*. If a ≤ b ≤ c, then c − a is at least as big as
both b − a and c − b, so a pair that skips over an item is never closer than the pairs it skips over. That reduces "the
smallest difference between any two items" from O(n²) pairs to n − 1 neighbouring pairs.

```pycon
>>> nums = [40, 11, 25, 9, 31]
>>> s = sorted(nums)
>>> min(b - a for a, b in zip(s, s[1:]))   # closest pair must be neighbours after sorting
2
```

### The order itself becomes usable

Two pointers from both ends (lesson 6.1) and binary search (lesson 12) both need sorted input. Sorting first, for
O(n log n), and then running an O(n) or O(log n) technique is one of the most common shapes in interview solutions.

### Intervals line up

Sorting intervals by their start makes overlapping intervals neighbours, so merging them or checking for clashes is one
pass. That's the whole of lesson 13.2.

### Custom orders answer the question directly

Sometimes the sorted order *is* the answer: sort by frequency, by a computed score, by a rule given in the problem. Then
the work is in writing the right key. Two of the worked problems below are this kind.

## Spotting it in a problem

The signals are questions about **pairs**, **neighbours**, **overlaps**, **duplicates**, **grouping** or the **closest**
values, where the original order doesn't matter or can be carried along. Constraints are a strong hint too: with n up to
10⁵, O(n²) is too slow, but O(n log n) is comfortable, and "sort, then walk" is often the intended solution.

One warning: sorting loses the original positions. If the answer must refer to the original indices, sort pairs of
`(value, index)` instead, or sort the indices by value: `sorted(range(n), key=nums.__getitem__)`.

## Worked problems

### LeetCode 1200 · Minimum Absolute Difference (Easy)

Given a list `arr` of distinct whole numbers, return every pair `[a, b]` with a < b whose difference is the smallest
difference between any two items, in ascending order. For `[4,2,1,3]` the answer is `[[1,2],[2,3],[3,4]]`.

Comparing every pair is O(n²). After sorting, the closest pairs are all neighbouring pairs, by the argument above, so
one pass finds the smallest neighbouring difference and a second pass collects every neighbouring pair with that
difference. Because the list is sorted, each pair comes out with a < b and the pairs come out in ascending order, which is
what the problem asks for, with no extra sorting.

```python
--8<-- "dsa/worked/l13_1.py:lc1200"
```

Sorting costs O(n log n) and the two passes O(n), so the total is O(n log n), with O(n) memory for the sorted copy and the
answer. The tests compare it with checking every pair.

### LeetCode 1636 · Sort Array by Increasing Frequency (Easy)

Sort `nums` so that values appearing fewer times come first. When two values appear equally often, put the larger value
first. For `[1,1,2,2,2,3]` the answer is `[3,1,1,2,2,2]`.

This is a custom order, so the work is in the key. Count each value with a `Counter`. Then each item's key is a tuple: its
count first, so rarer values come first, and then its value negated, so that among equal counts larger values come first.

```python
--8<-- "dsa/worked/l13_1.py:lc1636"
```

Counting is O(n) and sorting is O(n log n). Notice that we sort the items themselves, not the distinct values, so every
copy of a value gets the same key and the copies end up together automatically. The tests compare it with building the
answer value by value.

### LeetCode 451 · Sort Characters By Frequency (Medium)

Rearrange the string `s` so that its characters appear in order of decreasing frequency, with all copies of a character
together. Any order among characters with the same frequency is accepted. For `"tree"` both `"eert"` and `"eetr"` are
right.

Count the characters, sort the *distinct* characters by count, largest first, and write each one out as many times as it
appears. Sorting the distinct characters rather than the whole string is a small but real saving: there are at most a few
dozen distinct characters, so the sort is cheap, and building the result is O(n).

```python
--8<-- "dsa/worked/l13_1.py:lc451"
```

Counting and building are O(n), and sorting k distinct characters is O(k log k), so the whole thing is O(n + k log k). The
bucket idea from lesson 5.2 would avoid even that sort, but with at most 62 letters and digits it makes no practical
difference. Because several answers are accepted, the tests don't compare with one fixed string; they check that the
answer uses exactly the same characters, keeps each character's copies together, and lists the groups in non-increasing
order of frequency.

## Mistakes people make

`x = x.sort()` sets x to `None`, because `sort` works in place and returns nothing. Sorting inside a loop that runs n times
turns an O(n log n) step into O(n² log n). Forgetting that sorting loses original positions breaks problems that ask for
indices. And getting a tie-breaking rule backwards (larger first instead of smaller first) passes most tests and fails the
ones that check ties, so read the tie rule twice.

## Practice

--8<-- "practice-13.1.md"

## Check yourself

??? question "Sort a list of (name, score) pairs by score descending, breaking ties by name ascending."
    `sorted(pairs, key=lambda p: (-p[1], p[0]))`.

??? question "Why is checking only neighbours enough to find the smallest difference in a sorted list?"
    For a ≤ b ≤ c, c − a is at least both b − a and c − b, so a pair that isn't neighbouring is never closer than some
    neighbouring pair.

??? question "Sort words by length, shortest first, breaking ties in reverse alphabetical order."
    Sort by the word with `reverse=True` first, then sort by `len`. Stability keeps the reverse alphabetical order
    among words of equal length. (A reverse sort in Python also keeps equal items in their original order.)

## Follow-ups interviewers ask

??? question "Sort by frequency, then by value descending. How do you write the key?"
    key=lambda x: (count[x], -x). Tuples compare item by item, and negating a number reverses its order.

??? question "What if the items can't be negated, like strings, for a descending tie-break?"
    Sort twice, using stability: first by the secondary key in the desired order, then by the primary key. Or use functools.cmp_to_key with a comparison
    function.

??? question "Why might sorting be the wrong first step?"
    It costs O(n log n) and loses the original positions. If the problem needs indices, keep them with the values, or look for a hash-based O(n) method.
<div class="done-box" data-lesson="13.1"></div>
