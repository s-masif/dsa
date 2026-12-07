# 5.2 Counting with hash maps

*Core · about 30 minutes · builds on [5.1](hash-maps.md), [4.2](strings.md)*

**You already know** that a dict answers "is this key here, and what's stored with it?" in O(1) on average.

**After this lesson you'll be able to** count occurrences with `Counter`, group items by a computed signature, and use
counts as array indices (bucket by frequency) to avoid sorting.

## The problem

Are two words anagrams of each other (same letters, same number of times)? Sorting both and comparing works in
O(n log n). But the question is really about **how many of each letter**, and counting is O(n).

## The idea: a dict from item to count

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

`collections.Counter` runs this loop for you, and two Counters compare equal when every count matches.

```python
--8<-- "dsa/u05_hashing.py:is-anagram"
```

For lowercase-only input, the 26-slot array from lesson 4.2 does the same job with less overhead.

## Pattern: group by a signature

**Group anagrams:** given a list of words, put anagrams together. Two words belong together exactly when they have the
same **signature**: something computed from a word that's identical for all its anagrams and different otherwise.
The sorted letters work as a signature; so does the tuple of 26 counts.

```python
--8<-- "dsa/u05_hashing.py:group-anagrams"
```

`defaultdict(list)` creates an empty list the first time a key is used, so `groups[key].append(w)` needs no
"is the key present?" check.

**Time and memory:** n words of length up to L: sorting each word costs O(L log L), so O(n · L log L) in total. With the 26-count
tuple as the key it's O(n · L).

## Pattern: counts as indices (bucketing)

**Top k frequent:** return the k values that occur most often. Sorting the (value, count) pairs by count is
O(n log n). But a count can only be between 1 and n, so we can use the count itself as an **array index**:
`bucket[c]` holds the values seen exactly c times. Reading the buckets from high to low gives the most frequent first.

```python
--8<-- "dsa/u05_hashing.py:top-k"
```

**Time and memory:** counting O(n), filling the buckets O(n), reading them O(n): **O(n) time and O(n) space.** Using a number as
an index instead of comparing numbers is the same trick as counting sort (lesson 15.4).

## Common mistakes

- Relying on `Counter` equality with zero counts on old Python versions. Since Python 3.10 a key with count 0 and
  a missing key compare as equal (see below); before 3.10 they didn't.
- Using `sorted(word)` as a dict key: it's a list, which is unhashable. Use `"".join(sorted(word))` or a tuple.
- Forgetting the bucket array needs size n + 1, because a count can equal n.

```pycon
>>> Counter(a=1, b=0) == Counter(a=1)      # Python 3.10+: zero counts are ignored in ==
True
```

## When to reach for it

- "**Anagram**", "**permutation of**", "**same characters**": compare counts.
- "**Most / least frequent**", "**appears more than n/2 times**", "**k most common**": count, then pick.
- "**Group** items that are equivalent under some rule": find a signature, use it as a dict key.

## Practice

--8<-- "practice-5.2.md"

## Quick check

??? question "Give a signature for grouping strings that are equal when you ignore letter case."
    `s.lower()`. Any function that's equal exactly for the items you want grouped together works.

??? question "Why is bucketing by count O(n) while sorting by count is O(n log n)?"
    Counts are integers between 1 and n, so they can be used directly as array indices; no comparisons between counts
    are needed.

<div class="done-box" data-lesson="5.2"></div>
