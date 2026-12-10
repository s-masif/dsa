# 5.2 Counting with hash maps

*Core · about 50 minutes · builds on [4.2](strings.md), [5.1](hash-maps.md)*

Many problems that look different on the surface are really about the same thing: *how many of each*. Are two words
made of the same letters? Which value appears most often? Can this note be cut out of that magazine? Which words in
this list belong together? In each case, once you've counted things, the answer is easy. Counting is the second big
role for hash maps, after the "have I seen it?" role of the last lesson, and it's important enough to deserve a lesson
of its own.

We'll start with the basic counting loop and Python's `Counter`, which writes that loop for you. Then we'll look at
the three main things people do with counts: compare them, group by them, and use them as positions in a list. That
last one is a lovely trick that sometimes lets you skip sorting entirely.

## Counting, by hand and with Counter

Suppose you want to know whether `"listen"` and `"silent"` are anagrams, meaning they use the same letters the same
number of times. One way is to sort the letters of both and compare: `sorted("listen") == sorted("silent")`. That works
and costs O(n log n). But notice that the order of the letters is irrelevant to the question. All that matters is how
many of each letter there are, and counting takes O(n).

The basic counting loop keeps a dict from item to count:

```pycon
>>> counts = {}
>>> for ch in "banana":
...     counts[ch] = counts.get(ch, 0) + 1
...
>>> counts
{'b': 1, 'a': 3, 'n': 2}
>>> from collections import Counter
>>> Counter("banana") == Counter("nabana")
True
```

`collections.Counter` runs that loop for you. It behaves like a dict, returns 0 for items it hasn't seen instead of
raising an error, and two Counters compare equal when every count matches. So the anagram check is one line:

```python
--8<-- "dsa/u05_hashing.py:is-anagram"
```

One detail of `Counter` matters for later lessons. Since Python 3.10, a key with count 0 and a missing key compare as
equal, so removing items from a Counter by decrementing doesn't spoil comparisons. Before 3.10 it did, and you had to
delete keys that reached 0.

```pycon
>>> Counter(a=1, b=0) == Counter(a=1)      # Python 3.10+: zero counts are ignored in ==
True
```

When the input is only lowercase letters, the 26-slot list from lesson 4.2 does the same job with less overhead. Both
are common in published solutions, so be comfortable reading either.

## The kinds of counting problems

### Comparing counts

This is the anagram family. Two collections are "the same up to order" exactly when their counts agree. The variants
are endless: is one string a rearrangement of another, can the letters of a string be rearranged into a palindrome
(at most one letter may have an odd count), does one collection contain *at least* the counts of another. That last
one is the worked problem Ransom Note below. When the comparison has to be repeated for every window of a long
string, you combine counting with the sliding window of lesson 7.1.

### Grouping by a signature

Here the job is to put equivalent items together. The trick is to find a *signature*: something you can compute from
each item that is identical for items that belong together and different for items that don't. Then a dict from
signature to list of items does the grouping in one pass.

For anagrams, the sorted letters make a good signature: `"eat"`, `"tea"` and `"ate"` all sort to `"aet"`.

```python
--8<-- "dsa/u05_hashing.py:group-anagrams"
```

`defaultdict(list)` creates an empty list the first time a new key is used, so `groups[key].append(w)` needs no "is
this key present?" check. With n words of length up to L, sorting each word costs O(L log L), so the whole job is
O(n·L log L). The worked problem Group Anagrams below uses the tuple of 26 letter counts as the signature instead,
which brings it down to O(n·L).

Signatures are a general idea, not an anagram trick. To group strings that are equal when you ignore case, the
signature is `s.lower()`. To group points on the same horizontal line, it's the y coordinate. To group words that are
shifts of each other ("abc", "bcd", "xyz"), it's the list of gaps between neighbouring letters. Whenever a problem
says "group items that are equivalent under some rule", ask what the signature is.

### Picking by frequency

The third family asks for the most common, least common, or k most common items, or for an item that appears more than
some number of times. Count first, then pick. Picking the single most common value is a `max` over the counts. Picking
the k most common is the worked problem Top K Frequent Elements below, which has three good answers of different
costs.

### Counts as positions in a list

The last idea is less obvious but very useful. A count is a whole number between 1 and n. That means you can use a
count as a *position* in a list, and put each value into the slot for its count. Reading the slots from high to low
then gives you the values from most to least frequent, without ever comparing two counts with each other. This is
called *bucketing*, and it's how the solution to Top K below runs in O(n). It's the same idea as counting sort in lesson
15.4, which sorts numbers from a small range by using them as positions.

## Spotting it in a problem

The strongest words are **anagram**, **permutation of**, **rearrange**, and **same characters**: compare counts. Then
**most frequent**, **least frequent**, **k most common**, **appears more than n/2 times**: count, then pick. Then
**group**, **bucket**, **categorise** items that are equivalent under a rule: find a signature. And "can A be built
from B" is a count comparison where B needs at least as many of everything as A.

If a problem asks for the counts *in every window* of a long input, combine this lesson with the sliding window. If it
asks for the order of first appearance or something about positions, counts alone won't be enough; you'll also need
to store positions.

## Worked problems

### LeetCode 383 · Ransom Note (Easy)

Given two strings `ransomNote` and `magazine`, decide whether the note can be built from letters cut out of the
magazine, where each letter in the magazine can be used only once. `"aa"` can be built from `"aab"`, but not from
`"ab"`.

The slow way is to look up each letter of the note in the magazine and cross it out, which is O(n·m) because finding
and removing a letter in a list is O(m). The counting way asks the real question directly: does the magazine have at
least as many of each letter as the note needs? Count the magazine's letters once. Then go through the note, using up
one letter at a time; if any count goes below zero, the magazine has run out of that letter.

```python
--8<-- "dsa/worked/l05_2.py:lc383"
```

The time is O(n + m) and the extra memory is O(number of distinct letters), at most 26 here. Another neat way to write
it in Python is `not Counter(ransomNote) - Counter(magazine)`, because subtracting Counters keeps only the positive
differences, which are exactly the letters the magazine is short of. It's worth recognising, but the loop above is
easier to explain.

### LeetCode 49 · Group Anagrams (Medium)

Given a list of strings `strs`, group the anagrams together, in any order. For `["eat","tea","tan","ate","nat","bat"]`
one valid answer is `[["bat"],["nat","tan"],["ate","eat","tea"]]`.

This is the signature idea from above. The version earlier in the lesson used the sorted letters as the signature.
Here we use the 26 letter counts, turned into a tuple so that it can be a dict key. Every anagram of a word has exactly
the same 26 counts, and any two words that aren't anagrams differ in at least one count.

```python
--8<-- "dsa/worked/l05_2.py:lc49"
```

Counting a word of length L takes O(L), and building and hashing the 26-tuple takes O(26), so the whole job is
O(n·(L + 26)), which is O(n·L) for the lowercase letters the problem promises. The extra memory is O(n·L) for the
groups. In an interview, it's good to mention both signatures and why the counting one is faster on long words. In
practice, for short words, the sorted version is often just as fast, because sorting a few letters is quick and
Python's sort runs in C.

### LeetCode 347 · Top K Frequent Elements (Medium)

Given a list `nums` and a number `k`, return the k values that appear most often, in any order. The answer is promised
to be unique. The follow-up asks for something better than O(n log n).

Counting comes first, with a `Counter`. After that there are three reasonable ways to pick the top k. You can sort the
distinct values by count, which is O(n log n). You can keep a heap of size k (lesson 19.2), which is O(n log k). Or you
can use bucketing, which is O(n), and is what the follow-up is hinting at.

Bucketing uses each count as a position. Make a list of n + 1 empty buckets, and put each value into the bucket for
its count, so `bucket[c]` holds the values that appear exactly c times. A count can be as large as n (when every item is
the same value), which is why the list needs n + 1 slots. Then walk the buckets from the highest count down, collecting
values until you have k of them.

```python
--8<-- "dsa/u05_hashing.py:top-k"
```

Counting is O(n), filling the buckets is O(number of distinct values), and walking them is O(n) because there are n + 1
buckets and each value is collected at most once. So the total is O(n) time and O(n) extra memory. Python's
`Counter.most_common(k)` is the one-line alternative, and it's what many published solutions use; in CPython it hands the
work to `heapq.nlargest`, the heap method. The tests check the bucket version against sorting by
count on random lists built so that the answer is unique, as the problem promises.

## Mistakes people make

Using `sorted(word)` directly as a dict key fails, because it's a list; join it into a string or turn it into a tuple.
Sizing the bucket list as n instead of n + 1 crashes when one value makes up the whole list. Comparing Counters that
contain zero counts behaves differently before Python 3.10, which matters if you ever run on an older Python. And
sorting to find "the most frequent" when a single `max` would do costs O(n log n) for an O(n) job.

## Practice

--8<-- "practice-5.2.md"

## Check yourself

??? question "Give a signature for grouping strings that are equal when you ignore letter case."
    `s.lower()`. Any function that gives the same value exactly for the items you want grouped together works.

??? question "Why is bucketing by count O(n) while sorting by count is O(n log n)?"
    Counts are whole numbers between 1 and n, so they can be used directly as list positions. No two counts are ever
    compared with each other.

??? question "When can the letters of a string be rearranged into a palindrome?"
    When at most one letter has an odd count. In a palindrome every letter is paired with its mirror, except possibly
    one in the middle.

## Follow-ups interviewers ask

??? question "Top K Frequent Elements in better than O(n log n)?"
    Bucket the values by count: a list where index c holds the values seen c times. Counts are at most n, so filling and reading the buckets from the top
    is O(n).

??? question "Group Anagrams with very long words: is sorting each word the best key?"
    Sorting costs O(L log L) per word. A tuple of 26 letter counts is O(L) to build and works as a key, so for long words it's faster.

??? question "What if the input is a stream and you can't keep every item?"
    Exact counts need memory for every distinct item. If that's too much, interviewers usually want you to mention approximate counting, such as keeping
    only k candidates (the Misra–Gries idea) or a count-min sketch, without implementing them.
<div class="done-box" data-lesson="5.2"></div>
