# 31.1 String matching

*Extended · about 50 minutes · builds on [4.2](../core/strings.md), [3.5](../foundations/modular-arithmetic.md), [7.1](../core/sliding-window-fixed.md)*

**You already know** fixed-size sliding windows and modular arithmetic.

**After this lesson you'll be able to** find every place a pattern appears in a text in one pass, using a rolling hash or
KMP, and you'll know what the Z-function is for.

## The problem

Checking the pattern at every position costs O(n · m) in the worst case (text `aaaa…a`, pattern `aa…ab`). In Python,
`text.find(pattern)` is fast in practice and is the right tool unless the interviewer asks for the algorithm or the
problem needs more than plain search (many patterns, repeated substrings, borders).

## Rolling hash (Rabin–Karp): a sliding window over characters

Treat each window of m characters as a number in base B, modulo a large prime. Sliding the window removes the leading
character's contribution and adds the new one, in O(1) (lesson 7.1's idea, with multiplication):

```python
--8<-- "dsa/u30_extended.py:rabin-karp"
```

Different strings can have the same hash (a **collision**), so a hash match is confirmed by comparing the strings.
With a large modulus collisions are rare, so the expected time is O(n + m). Rolling hashes also compare **any two
substrings** in O(1) after O(n) preparation, which powers problems like "longest duplicate substring" (with binary
search on the length).

## KMP: never re-read the text

When a match fails after k matching characters, the naive method restarts one position later and re-reads text. KMP
precomputes, for every prefix of the pattern, the length of its longest proper **border** (a prefix that's also a
suffix). After a mismatch it falls back to that border and continues, without moving backwards in the text.

```python
--8<-- "dsa/u30_extended.py:kmp"
```

**Time and memory:** O(m) to build `pi`, O(n) to scan: the fallback loop runs at most as many times as k has increased, the
amortized argument of lesson 2.3. `prefix_function(pattern + "#" + text)` is another common way to search.

## Z-function

`z[i]` is the length of the longest prefix of s that starts again at position i. Computed in O(n) by reusing the
rightmost match found so far:

```python
--8<-- "dsa/u30_extended.py:z"
```

Searching works with `z_function(pattern + "#" + text)`: positions where z equals m are matches.

All three are checked against direct comparison at every position on 2,000 random cases, and `pi` and `z` against their
definitions.

## Practice

--8<-- "practice-31.1.md"

<div class="done-box" data-lesson="31.1"></div>
