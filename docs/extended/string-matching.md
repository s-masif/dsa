# 31.1 String matching

*Extended · about 75 minutes · builds on [2.3](../foundations/cases-and-amortized.md), [3.5](../foundations/modular-arithmetic.md), [7.1](../core/sliding-window-fixed.md)*

Finding a word inside a longer text is one of the oldest problems in computing. Python solves it for you: `text.find(pattern)` is fast and reliable, and in day-to-day code it is the
correct tool.

So why learn the algorithms? Because some problems need more than "where does this pattern first appear". They ask, for example:

- whether a string is built from a repeated block;
- what the shortest palindrome is that starts with a given string;
- which substring appears twice.

Those questions are answered by the *ideas* inside the matching algorithms: rolling hashes, borders, and the Z-function.

This lesson explains three classic methods, *Rabin–Karp*, *KMP* and the *Z-function*, each built around one idea. Then it uses those ideas on problems where `find` alone is not enough.

## Why the obvious method can be slow

The direct method checks the pattern at every position of the text.

- Usually, a mismatch comes quickly, and it is fast.
- But in the worst case, such as searching for `aa…ab` in `aaaa…a`, each check reads almost the whole pattern before it fails. So the total is O(n · m).

The methods below all run in O(n + m), because they never do again work that they have already done.

## Rolling hash (Rabin–Karp): a sliding window over characters

Treat each window of m characters as a number in some base B, taken modulo a large prime, so that it fits in a machine word. That number is the window's *hash*.

Sliding the window by one character removes the leading character's contribution, and adds the new one. That takes O(1). It is the sliding window of lesson 7.1, with multiplication instead of
addition.

```python
--8<-- "dsa/u30_extended.py:rabin-karp"
```

**Collisions.** Different strings can have the same hash: a *collision*. So a matching hash is confirmed by comparing the actual strings. With a large modulus, collisions are rare, and the
expected time is O(n + m).

**The bigger benefit of rolling hashes:** after O(n) preparation, they compare *any two substrings* of a string in O(1). That is what makes problems like "the longest substring that appears
twice" fast, as the last worked problem shows.

## KMP: never re-read the text

When the direct method fails after k matching characters, it moves one position along and starts again. It reads text that it has already seen. The *Knuth–Morris–Pratt* algorithm avoids that,
because it knows, in advance, how much of the match it can keep.

**The key idea is a *border*:** a prefix of a string that is also a suffix of it (but not the whole string). For `abab`, the longest border is `ab`.

1. KMP calculates in advance, for every prefix of the pattern, the length of its longest border. It stores them in a list called `pi`.
2. When a mismatch happens after k matching characters, the last k characters of the text equal the first k of the pattern.
3. So the longest border of that prefix tells you how much of the pattern still matches the text now.
4. Fall back to that border and continue, without ever moving backwards in the text.

```python
--8<-- "dsa/u30_extended.py:kmp"
```

**Cost.** Building `pi` takes O(m), and the scan O(n).

**The inner fallback loop looks worrying,** but it is the amortized argument of lesson 2.3:

- the match length k goes up by at most one for each character;
- each fallback lowers it;
- so the total number of fallbacks cannot be more than the total number of increases.

**Another common way to search** is `prefix_function(pattern + "#" + text)`. Positions where the value equals m mark the ends of matches. The `#` is a separator that appears in neither string,
so no border can run across it.

## Z-function

The *Z-function* gives, for each position i of a string s, the length of the longest prefix of s that starts again at position i. It is calculated in O(n), by remembering the rightmost stretch
that is already known to match a prefix, and using it again.

```python
--8<-- "dsa/u30_extended.py:z"
```

**Searching** works with `z_function(pattern + "#" + text)`: the positions where z equals m are matches.

**KMP's `pi` and the Z-function carry the same information in different forms.** Most problems can be solved with either. Use whichever you remember more reliably.

All three methods are checked:

- against direct comparison at every position, on 2,000 random cases;
- `pi` and `z` against their definitions;
- the KMP, Rabin–Karp and Z-function results against TheAlgorithms' implementations.

## The kinds of string-matching problems

**Plain search.** Where does the pattern occur? `find`, or any of the three methods.

**Periodicity.** Is the string a block repeated several times? What is its shortest period? The longest border answers it directly:

- if the longest border has length b, the shortest period is n − b;
- the string is a repetition exactly when that period divides n.

Repeated Substring Pattern, below.

**Palindromes and reversals.** Comparing a string with its reverse changes palindrome questions into border questions. Shortest Palindrome, below.

**Repeated or common substrings.** The longest substring that appears twice; the longest common substring of two strings. Binary search on the length, and use rolling hashes to check each length
in O(n). Longest Duplicate Substring, below.

**Many patterns at once.** Searching for many words in one text uses a trie (lesson 20.1), or its extension, the *Aho–Corasick automaton*, which is beyond this handbook.

## Spotting it in a problem

**Look for:** "**occurrence**", "**substring**", "**pattern**", "**repeated**", "**period**", "**prefix that is also a suffix**", and palindromes built by adding characters at one end.

If the input is long (10⁵ characters or more), and the obvious solution compares substrings again and again, a rolling hash or a border array is probably the intended tool.

## Worked problems

### LeetCode 28 · Find the Index of the First Occurrence in a String (Easy)

Return the index of the first occurrence of `needle` in `haystack`, or −1.

- In Python, `haystack.find(needle)` is the honest answer. Say it first.
- If the interviewer asks for an algorithm, KMP gives O(n + m) in the worst case. That is what our wrapper uses.

The tests compare it with `find`.

### LeetCode 459 · Repeated Substring Pattern (Easy)

Can the string `s` be built by repeating one of its substrings several times? `"abab"` can (`"ab"` twice); `"aba"` cannot.

**The reasoning goes both ways:**

- If `s` is a block of length p repeated, then `s` shifted by p lines up with itself. So `s` has a border of length n − p.
- Conversely, if the longest border has length b > 0, and the shift n − b divides n, then `s` is a repetition of its first n − b characters.

So one call to the prefix function decides it.

```python
--8<-- "dsa/worked/l31_1.py:lc459"
```

**Cost.** O(n) time and memory.

There is also a famous one-line method: `s in (s + s)[1:-1]`, which is true exactly when `s` is a repetition. It is worth knowing, and proving it is a good exercise.

The tests compare the function with trying every block length that divides n.

### LeetCode 686 · Repeated String Match (Medium)

What is the smallest number of times that you must repeat string `a`, so that `b` becomes a substring of the result? Return −1 if no number of repeats works.

1. **The result must be at least as long as `b`.** So at least ⌈len(b) / len(a)⌉ copies are needed.
2. **But `b` might start part-way into the first copy of `a`.** That can need one more copy.
3. **If `b` is not a substring of that many copies, more copies will not help,** because they only add more of the same repeating text.

So check exactly two counts.

```python
--8<-- "dsa/worked/l31_1.py:lc686"
```

**Cost.** Each check is a KMP search over O(len(a) + len(b)) characters. So the whole thing is linear.

**The expression `−(−x // y)`** is ceiling division with integers.

The tests compare it with trying every number of copies, up to a safe limit.

### LeetCode 214 · Shortest Palindrome (Hard)

You may add characters only at the *front* of `s`. Return the shortest palindrome that you can make. For `"aacecaaa"`, the answer is `"aaacecaaa"`.

**Whatever you add in front must mirror the end of `s`.** So the best that you can do is keep the longest *palindromic prefix* of `s`, and mirror the rest in front of it. For `"aacecaaa"`:

- the longest palindromic prefix is `"aacecaa"`;
- the rest is `"a"`;
- the answer is `"a" + s`.

**Checking every prefix for being a palindrome is O(n²).** Here is the border method:

1. A prefix of `s` is a palindrome exactly when it equals the corresponding suffix of the reversed string.
2. So build `s + "#" + reversed(s)`, and calculate its prefix function.
3. The last value is the length of the longest prefix of the whole thing that is also a suffix of it.
4. Because of the `#`, that is the longest prefix of `s` that is also a suffix of `reversed(s)`. That is the longest palindromic prefix.

```python
--8<-- "dsa/worked/l31_1.py:lc214"
```

**Cost.** O(n) time and memory, where the direct method is O(n²).

**The separator is important.** Without it, a border could run across the middle, and be longer than `s`.

The tests compare the function with checking every prefix, from the longest down.

### LeetCode 1044 · Longest Duplicate Substring (Hard)

Return a longest substring that appears at least twice in `s` (the two copies may overlap), or `""` if there is none. `s` can be 30,000 characters long.

**Two observations make this fast:**

1. **If some substring of length L appears twice, then so does some substring of every shorter length** (just shorten both copies). So the lengths that work form a block "yes, yes, …, yes, no,
   no". Binary search on the answer (lesson 12.3) finds the largest one.
2. **Checking one length L means comparing all n − L + 1 substrings of that length.** A rolling hash does that in O(n):
    - calculate every substring's hash with prefix hashes;
    - put them in a dictionary;
    - confirm any repeated hash by comparing the actual strings, because of collisions.

```python
--8<-- "dsa/worked/l31_1.py:lc1044"
```

**Cost.** Binary search makes O(log n) checks of O(n) each (plus the rare confirmations). So about O(n log n).

**The modulus 2⁶¹ − 1 is a large prime** that makes accidental collisions very unlikely. But the code still confirms every match. So a collision can only cost time; it can never give a wrong
answer.

A *suffix array* solves this problem in O(n log n) with no hashing, but it is much more code.

Several answers can be correct. So the tests check that the answer appears twice, and has the largest possible length, found by checking every substring.

## Mistakes people make

1. **Trusting a hash match without confirming it.** It gives wrong answers when collisions happen.
2. **Forgetting the separator** in `pattern + "#" + text` or `s + "#" + reversed(s)`. Borders can then run across the join.
3. **In KMP, moving backwards in the text, or resetting the match length to 0 instead of falling back to the border.** It loses matches.
4. **In Repeated String Match, checking only ⌈len(b) / len(a)⌉ copies.** It misses matches that start part-way into the first copy.

## Practice

--8<-- "practice-31.1.md"

## Check yourself

??? question "What's the longest border of 'abcab', and what does it say about the string's period?"
    'ab', of length 2. So the shortest period is 5 − 2 = 3: the string repeats every 3 characters ('abc' 'ab').

??? question "Why is the KMP scan O(n) even though it has an inner loop?"
    The match length grows by at most one for each text character, and each fallback makes it smaller. So there are at most n fallbacks in total.

??? question "In Longest Duplicate Substring, why does binary search on the length work?"
    If a length L repeats, every shorter length repeats too. So the lengths that work form a single block, starting at 1.

## Follow-ups interviewers ask

??? question "KMP or rolling hash?"
    KMP is guaranteed O(n + m), with no false matches. A rolling hash is simpler to adapt (searching for many patterns, binary search on length), but it must handle
    collisions, by checking a match or by using two hashes.

??? question "What does the KMP failure table store?"
    For each prefix of the pattern, the length of the longest proper prefix that is also a suffix. It tells you how far to fall back after a mismatch, without moving backwards
    in the text.

??? question "How would you find the longest repeated substring?"
    Binary search on the length. For each length, check with a rolling hash whether any substring of that length appears twice. O(n log n) expected.
<div class="done-box" data-lesson="31.1"></div>
