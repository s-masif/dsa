# 5.2 Counting with hash maps

*Core · about 50 minutes · builds on [4.2](strings.md), [5.1](hash-maps.md)*

Many problems look different on the surface but are really about the same thing: *how many of each?* For example:

- Are two words made of the same letters?
- Which value appears most often?
- Can this note be cut out of that magazine?
- Which words in this list belong together?

In each case, when you have counted things, the answer is easy. Counting is the second big role for hash maps, after the "have I seen it?" role of lesson
5.1. It is important enough to have its own lesson.

We start with the basic counting loop, and with Python's `Counter`, which writes that loop for you. Then we look at the three main things that people do
with counts:

1. compare them;
2. group items by them;
3. use them as positions in a list.

The third one is a clever trick that sometimes lets you avoid sorting completely.

## Counting, by hand and with Counter

Suppose that you want to know whether `"listen"` and `"silent"` are *anagrams*: words that use the same letters the same number of times.

- **One way:** sort the letters of both words and compare: `sorted("listen") == sorted("silent")`. That works, and it costs O(n log n).
- **A better way:** notice that the order of the letters is not important to the question. Only *how many of each letter* is important. Counting takes O(n).

The basic counting loop keeps a dict from each item to its count:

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

`counts.get(ch, 0)` returns the current count, or 0 if `ch` is not in the dict yet.

`collections.Counter` runs that loop for you. It behaves like a dict, with two useful differences:

- For an item that it has not seen, it returns 0 instead of raising an error.
- Two Counters are equal when every count matches.

So the anagram check is one line:

```python
--8<-- "dsa/u05_hashing.py:is-anagram"
```

**One detail of `Counter` is important for later lessons.** Since Python 3.10, a key with count 0 and a missing key compare as equal. So if you remove items
from a Counter by subtracting 1, comparisons still work. Before 3.10, they did not: you had to delete keys that reached 0.

```pycon
>>> Counter(a=1, b=0) == Counter(a=1)      # Python 3.10+: zero counts are ignored in ==
True
```

When the input has only lowercase letters, the 26-slot list from lesson 4.2 does the same job with less overhead. Published solutions use both, so be
comfortable reading either.

## The kinds of counting problems

### Comparing counts

This is the anagram family. Two collections are "the same, apart from order" exactly when their counts agree. There are many variants:

- Is one string a rearrangement of another?
- Can the letters of a string be rearranged into a palindrome? (At most one letter may have an odd count.)
- Does one collection have *at least* the counts of another? That is the worked problem Ransom Note below.

Sometimes you must repeat the comparison for every window of a long string. Then you combine counting with the sliding window of lesson 7.1.

### Grouping by a signature

Here the job is to put equivalent items together. The trick is to find a *signature*: a value that you calculate from each item, with two properties:

- it is the same for items that belong together;
- it is different for items that do not belong together.

Then a dict from signature to a list of items does the grouping in one pass.

For anagrams, the sorted letters make a good signature: `"eat"`, `"tea"` and `"ate"` all sort to `"aet"`.

```python
--8<-- "dsa/u05_hashing.py:group-anagrams"
```

`defaultdict(list)` makes an empty list the first time that a new key is used. So `groups[key].append(w)` does not need an "is this key present?" check.

**Cost.** With n words of length up to L, sorting each word costs O(L log L). So the whole job is O(n·L log L). The worked problem Group Anagrams below uses the
tuple of 26 letter counts as the signature instead. That brings the cost down to O(n·L).

**Signatures are a general idea, not only an anagram trick.** Some more examples:

| Items to group | Signature |
| --- | --- |
| strings that are equal when you ignore case | `s.lower()` |
| points on the same horizontal line | the y coordinate |
| words that are shifts of each other ("abc", "bcd", "xyz") | the list of gaps between neighbouring letters |

Whenever a problem says "group items that are equivalent under some rule", ask: what is the signature?

### Picking by frequency

The third family asks for one of these:

- the most common item, or the least common;
- the k most common items;
- an item that appears more than some number of times.

The method is always: count first, then pick. To pick the single most common value, use a `max` over the counts. To pick the k most common, see the worked
problem Top K Frequent Elements below. It has three good answers with different costs.

### Counts as positions in a list

The last idea is less obvious, but very useful. A count is a whole number between 1 and n. So you can use a count as a *position* in a list, and put each value
into the slot for its count.

Then read the slots from high to low. That gives you the values from most frequent to least frequent, and you never compared two counts with each other.

This is called *bucketing*. It is how the solution to Top K below runs in O(n). It is the same idea as counting sort in lesson 15.4, which sorts numbers from a small
range by using them as positions.

## Spotting it in a problem

| Words in the problem | What to do |
| --- | --- |
| **anagram**, **permutation of**, **rearrange**, **same characters** | compare counts |
| **most frequent**, **least frequent**, **k most common**, **appears more than n/2 times** | count, then pick |
| **group**, **bucket**, **categorise** items that are equivalent under a rule | find a signature |
| "can A be built from B?" | compare counts: B needs at least as many of everything as A |

Two signs mean that counting alone is not enough:

- The problem asks for the counts *in every window* of a long input. Combine this lesson with the sliding window.
- The problem asks for the order of first appearance, or something about positions. Counts alone are not enough; you must also store positions.

## Worked problems

### LeetCode 383 · Ransom Note (Easy)

You get two strings, `ransomNote` and `magazine`. Decide whether you can build the note from letters cut out of the magazine. You can use each letter in the
magazine only once. `"aa"` can be built from `"aab"`, but not from `"ab"`.

**The slow way.** Find each letter of the note in the magazine, and cross it out. That is O(n·m), because finding and removing a letter in a list is O(m).

**The counting way** asks the real question directly: does the magazine have at least as many of each letter as the note needs?

1. Count the magazine's letters once.
2. Go through the note and use up one letter at a time.
3. If any count goes below zero, the magazine has run out of that letter.

```python
--8<-- "dsa/worked/l05_2.py:lc383"
```

**Cost.** The time is O(n + m). The extra memory is O(number of different letters), which is at most 26 here.

Another short way to write it in Python is `not Counter(ransomNote) - Counter(magazine)`. When you subtract Counters, Python keeps only the positive differences.
Those are exactly the letters that the magazine does not have enough of. It is worth recognising this form, but the loop above is easier to explain.

### LeetCode 49 · Group Anagrams (Medium)

Given a list of strings `strs`, group the anagrams together, in any order. For `["eat","tea","tan","ate","nat","bat"]`, one valid answer is
`[["bat"],["nat","tan"],["ate","eat","tea"]]`.

This is the signature idea from above. The earlier version used the sorted letters as the signature. Here we use the 26 letter counts, changed into a tuple so that
they can be a dict key.

Why this signature works:

- every anagram of a word has exactly the same 26 counts;
- two words that are not anagrams differ in at least one count.

```python
--8<-- "dsa/worked/l05_2.py:lc49"
```

What each important line does:

- `counts = [0] * 26` makes a new list of counts for each word.
- `counts[ord(ch) - ord("a")] += 1` counts one letter, as in lesson 4.2.
- `groups[tuple(counts)].append(word)` adds the word to its group. The tuple is the signature. A list cannot be a dict key, but a tuple can.

**Cost.** Counting a word of length L takes O(L). Building and hashing the 26-tuple takes O(26). So the whole job is O(n·(L + 26)), which is O(n·L) for the
lowercase letters that the problem promises. The extra memory is O(n·L) for the groups.

In an interview, mention both signatures, and say why the counting one is faster on long words. In practice, for short words, the sorted version is often just as
fast. Sorting a few letters is quick, and Python's sort runs in C.

### LeetCode 347 · Top K Frequent Elements (Medium)

Given a list `nums` and a number `k`, return the k values that appear most often, in any order. The problem promises that the answer is unique. The follow-up asks
for something better than O(n log n).

Counting comes first, with a `Counter`. After that, there are three reasonable ways to pick the top k:

| Method | Cost |
| --- | --- |
| Sort the different values by count | O(n log n) |
| Keep a heap of size k (lesson 19.2) | O(n log k) |
| Bucketing | O(n) |

The follow-up is asking for bucketing.

**How bucketing works here.** Bucketing uses each count as a position:

1. Make a list of n + 1 empty buckets.
2. Put each value into the bucket for its count. So `bucket[c]` holds the values that appear exactly c times.
3. Walk the buckets from the highest count down, and collect values until you have k of them.

Why n + 1 buckets? A count can be as large as n, when every item has the same value. Bucket n must exist.

```python
--8<-- "dsa/u05_hashing.py:top-k"
```

A small example: `nums = [1, 1, 1, 2, 2, 3]`, `k = 2`. The counts are 1 → 3, 2 → 2, 3 → 1. So `bucket[3] = [1]`, `bucket[2] = [2]` and `bucket[1] = [3]`. Walking
down from bucket 6, we collect 1, then 2, and stop: the answer is `[1, 2]`.

**Cost.** Counting is O(n). Filling the buckets is O(number of different values). Walking them is O(n), because there are n + 1 buckets and each value is collected at
most once. So the total is O(n) time and O(n) extra memory.

Python's `Counter.most_common(k)` is the one-line alternative, and many published solutions use it. In CPython, it gives the work to `heapq.nlargest`, which is the
heap method.

The tests check the bucket version against sorting by count. They use random lists that are built so that the answer is unique, as the problem promises.

## Mistakes people make

- **Using `sorted(word)` directly as a dict key.** It fails, because `sorted` returns a list. Join it into a string, or change it into a tuple.
- **Making the bucket list of size n instead of n + 1.** It crashes when one value makes up the whole list.
- **Comparing Counters that contain zero counts on an old Python.** Before Python 3.10, this behaves differently.
- **Sorting to find "the most frequent".** A single `max` does it in O(n); sorting costs O(n log n).

## Practice

--8<-- "practice-5.2.md"

## Check yourself

??? question "Give a signature for grouping strings that are equal when you ignore letter case."
    `s.lower()`. Any function works if it gives the same value exactly for the items that you want to group together.

??? question "Why is bucketing by count O(n) while sorting by count is O(n log n)?"
    Counts are whole numbers between 1 and n, so you can use them directly as list positions. The method never compares two counts with each other.

??? question "When can the letters of a string be rearranged into a palindrome?"
    When at most one letter has an odd count. In a palindrome, every letter has a partner at the mirror position, except possibly one letter in the middle.

## Follow-ups interviewers ask

??? question "Top K Frequent Elements in better than O(n log n)?"
    Bucket the values by count: a list where index c holds the values seen c times. Counts are at most n, so filling the buckets and reading them from the top is
    O(n).

??? question "Group Anagrams with very long words: is sorting each word the best key?"
    Sorting costs O(L log L) for each word. A tuple of 26 letter counts costs O(L) to build, and it works as a key. So for long words it is faster.

??? question "What if the input is a stream and you can't keep every item?"
    Exact counts need memory for every different item. If that is too much, interviewers usually want you to mention approximate counting, without writing it.
    Two examples: keep only k candidates (the Misra–Gries idea), or use a count-min sketch.
<div class="done-box" data-lesson="5.2"></div>
