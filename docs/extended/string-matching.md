# 31.1 String matching

*Extended · about 75 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [3.5](../foundations/modular-arithmetic.md), [7.1](../core/sliding-window-fixed.md)*

Finding a word inside a longer text is one of the oldest problems in computing, and Python solves it for you: `text.find(pattern)` is fast
and reliable, and in day-to-day code it's the right tool. So why learn the algorithms? Because some problems need more than "where does this
pattern first appear". They ask whether a string is built from a repeated block, what the shortest palindrome is that starts with a given
string, or which substring appears twice. Those questions are answered by the *ideas* inside the matching algorithms: rolling hashes,
borders, and the Z-function.

This lesson explains three classic methods, Rabin–Karp, KMP and the Z-function, each built around one idea, and then uses those ideas on
problems where `find` alone isn't enough.

## Why the obvious method can be slow

The direct method checks the pattern at every position of the text. Usually a mismatch comes quickly and it's fast, but in the worst case,
such as searching for `aa…ab` in `aaaa…a`, each check reads almost the whole pattern before failing, so the total is O(n · m). The methods
below all run in O(n + m), by never redoing work they've already done.

## Rolling hash (Rabin–Karp): a sliding window over characters

Treat each window of m characters as a number in some base B, taken modulo a large prime, so it fits in a machine word. That number is the
window's *hash*. Sliding the window by one character removes the leading character's contribution and adds the new one, which takes O(1): it's
the sliding window of lesson 7.1, with multiplication instead of addition.

```python
--8<-- "dsa/u30_extended.py:rabin-karp"
```

Different strings can have the same hash, a *collision*, so a matching hash is confirmed by comparing the actual strings. With a large modulus,
collisions are rare, and the expected time is O(n + m). The bigger benefit of rolling hashes is that, after O(n) preparation, they compare *any two
substrings* of a string in O(1). That's what makes problems like "the longest substring that appears twice" fast, as the last worked problem shows.

## KMP: never re-read the text

When the direct method fails after k matching characters, it moves one position along and starts again, re-reading text it has already seen. The
Knuth–Morris–Pratt algorithm avoids that by knowing, in advance, how much of the match it can keep.

The key notion is a *border*: a prefix of a string that's also a suffix of it (but not the whole string). For `abab`, the longest border is `ab`. KMP
precomputes, for every prefix of the pattern, the length of its longest border, in a list called `pi`. When a mismatch happens after k matching
characters, the last k characters of the text equal the first k of the pattern, so the longest border of that prefix tells you how much of the pattern
still matches the text right now. Fall back to that border and carry on, without ever moving backwards in the text.

```python
--8<-- "dsa/u30_extended.py:kmp"
```

Building `pi` takes O(m) and the scan O(n). The inner fallback loop looks worrying, but it's the amortized argument of lesson 2.3: the match length k
goes up by at most one per character, and each fallback lowers it, so the total number of fallbacks can't exceed the total number of increases.
`prefix_function(pattern + "#" + text)` is another common way to search: positions where the value equals m mark the ends of matches. The `#` is a
separator that appears in neither string, so no border can run across it.

## Z-function

The Z-function gives, for each position i of a string s, the length of the longest prefix of s that starts again at position i. It's computed in O(n)
by remembering the rightmost stretch that's already known to match a prefix, and reusing it.

```python
--8<-- "dsa/u30_extended.py:z"
```

Searching works with `z_function(pattern + "#" + text)`: the positions where z equals m are matches. KMP's `pi` and the Z-function carry the same
information in different forms, and most problems can be solved with either; use whichever you remember more reliably. All three methods are checked
against direct comparison at every position on 2,000 random cases, `pi` and `z` against their definitions, and the KMP, Rabin–Karp and Z-function results
against TheAlgorithms' implementations.

## The kinds of string-matching problems

**Plain search.** Where does the pattern occur? `find`, or any of the three methods.

**Periodicity.** Is the string a block repeated several times? What's its shortest period? The longest border answers it directly: if the longest border
has length b, the shortest period is n − b, and the string is a repetition exactly when that period divides n. Repeated Substring Pattern below.

**Palindromes and reversals.** Comparing a string with its reverse turns palindrome questions into border questions. Shortest Palindrome below.

**Repeated or common substrings.** The longest substring that appears twice, the longest common substring of two strings: binary search on the length, and
use rolling hashes to check each length in O(n). Longest Duplicate Substring below.

**Many patterns at once.** Searching for many words in one text uses a trie (lesson 20.1) or its extension, the Aho–Corasick automaton, which is beyond this
handbook.

## Spotting it in a problem

Look for "**occurrence**", "**substring**", "**pattern**", "**repeated**", "**period**", "**prefix that is also a suffix**", and palindromes built by adding
characters at one end. If the input is long (10⁵ characters or more) and the obvious solution compares substrings over and over, a rolling hash or a border
array is probably the intended tool.

## Worked problems

### LeetCode 28 · Find the Index of the First Occurrence in a String (Easy)

Return the index of the first occurrence of `needle` in `haystack`, or −1. In Python, `haystack.find(needle)` is the honest answer and should be said first.
If the interviewer asks for an algorithm, KMP gives O(n + m) in the worst case, which is what our wrapper uses; the tests compare it with `find`.

### LeetCode 459 · Repeated Substring Pattern (Easy)

Can the string `s` be built by repeating one of its substrings several times? `"abab"` can (`"ab"` twice); `"aba"` can't.

If `s` is a block of length p repeated, then `s` shifted by p lines up with itself, so `s` has a border of length n − p. Conversely, if the longest border has
length b > 0 and the shift n − b divides n, then `s` is a repetition of its first n − b characters. So one call to the prefix function decides it.

```python
--8<-- "dsa/worked/l31_1.py:lc459"
```

O(n) time and memory. There's also a famous one-line trick: `s in (s + s)[1:-1]`, which is true exactly when `s` is a repetition; it's worth knowing, and
proving it is a nice exercise. The tests compare the function with trying every block length that divides n.

### LeetCode 686 · Repeated String Match (Medium)

What's the fewest times you need to repeat string `a` so that `b` becomes a substring of the result? Return −1 if no number of repeats works.

The result must be at least as long as `b`, so at least ⌈len(b) / len(a)⌉ copies are needed. But `b` might start part-way into the first copy of `a`, which can
require one more copy. And if `b` isn't a substring of that many copies, more copies won't help, since they only add more of the same repeating text. So check
exactly two counts.

```python
--8<-- "dsa/worked/l31_1.py:lc686"
```

Each check is a KMP search over O(len(a) + len(b)) characters, so the whole thing is linear. The expression `−(−x // y)` is ceiling division with integers. The
tests compare it with trying every number of copies up to a safe limit.

### LeetCode 214 · Shortest Palindrome (Hard)

You may add characters only at the *front* of `s`. Return the shortest palindrome you can make. For `"aacecaaa"` the answer is `"aaacecaaa"`.

Whatever you add in front must mirror the end of `s`, so the best you can do is keep the longest *palindromic prefix* of `s` and mirror the rest in front of it.
For `"aacecaaa"`, the longest palindromic prefix is `"aacecaa"`, the rest is `"a"`, and the answer is `"a" + s`.

Checking every prefix for being a palindrome is O(n²). Here's the border trick. A prefix of `s` is a palindrome exactly when it equals the corresponding suffix of
the reversed string. So build `s + "#" + reversed(s)` and compute its prefix function. The last value is the length of the longest prefix of the whole thing that's
also a suffix of it, which, thanks to the `#`, is the longest prefix of `s` that's also a suffix of `reversed(s)`, which is the longest palindromic prefix.

```python
--8<-- "dsa/worked/l31_1.py:lc214"
```

O(n) time and memory, where the direct approach is O(n²). The separator matters: without it, a border could run across the middle and be longer than `s`. The tests
compare the function with checking every prefix from the longest down.

### LeetCode 1044 · Longest Duplicate Substring (Hard)

Return a longest substring that appears at least twice in `s` (the two copies may overlap), or `""` if there's none. `s` can be 30,000 characters long.

Two observations make this fast. First, if some substring of length L appears twice, then so does some substring of every shorter length (just shorten both copies).
So the lengths that work form a block "yes, yes, …, yes, no, no", and binary search on the answer (lesson 12.3) finds the largest one. Second, checking one length L
means comparing all n − L + 1 substrings of that length, which a rolling hash does in O(n): compute every substring's hash with prefix hashes, put them in a dictionary,
and confirm any repeated hash by comparing the actual strings, because of collisions.

```python
--8<-- "dsa/worked/l31_1.py:lc1044"
```

Binary search makes O(log n) checks of O(n) each (plus the rare confirmations), so about O(n log n). The modulus 2⁶¹ − 1 is a large prime that makes accidental collisions
very unlikely, but the code still confirms every match, so a collision can only cost time, never give a wrong answer. A suffix array solves this problem in O(n log n) with
no hashing, but it's much more code. Since several answers can be right, the tests check that the answer appears twice and has the largest possible length, found by
checking every substring.

## Mistakes people make

Trusting a hash match without confirming it gives wrong answers when collisions happen. Forgetting the separator in `pattern + "#" + text` or `s + "#" + reversed(s)` lets
borders run across the join. In KMP, moving backwards in the text, or resetting the match length to 0 instead of falling back to the border, loses matches. And in Repeated
String Match, checking only ⌈len(b) / len(a)⌉ copies misses matches that start part-way into the first copy.

## Practice

--8<-- "practice-31.1.md"

## Check yourself

??? question "What's the longest border of 'abcab', and what does it say about the string's period?"
    'ab', of length 2, so the shortest period is 5 − 2 = 3: the string repeats every 3 characters ('abc' 'ab').

??? question "Why is the KMP scan O(n) even though it has an inner loop?"
    The match length grows by at most one per text character and each fallback shrinks it, so there are at most n fallbacks in total.

??? question "In Longest Duplicate Substring, why does binary search on the length work?"
    If a length L repeats, every shorter length repeats too, so the lengths that work form a single block starting at 1.

## Follow-ups interviewers ask

??? question "KMP or rolling hash?"
    KMP is guaranteed O(n + m) with no false matches. A rolling hash is simpler to adapt (searching for many patterns, binary search on length) but must
    handle collisions by checking a match or using two hashes.

??? question "What does the KMP failure table store?"
    For each prefix of the pattern, the length of the longest proper prefix that is also a suffix. It tells you how far to fall back after a mismatch
    without moving backwards in the text.

??? question "How would you find the longest repeated substring?"
    Binary search on the length, and for each length check with a rolling hash whether any substring of that length appears twice. O(n log n) expected.
<div class="done-box" data-lesson="31.1"></div>
