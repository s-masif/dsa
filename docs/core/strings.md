# 4.2 Strings in Python

*Core · about 25 minutes · builds on [4.1](arrays.md)*

**You already know** that strings are immutable (lesson 1.1) and how arrays store items in numbered slots.

**After this lesson you'll be able to** build strings efficiently, convert between characters and numbers, count
letters with a 26-slot array, and use the string methods interview problems rely on.

## The problem

```python
result = ""
for word in words:
    result += word.upper() + " "
```

Because a string can't change, each `+=` may build a brand-new string and copy everything built so far. For n
pieces of total length L, that can cost on the order of L × n character copies. CPython sometimes optimises this
pattern in place, but you shouldn't rely on that: other Pythons don't, and the optimisation is easily defeated.

## The idea: collect pieces, join once

Put the pieces in a list (cheap appends) and join them once at the end. `str.join` measures the total length, makes
one string of that size and copies each piece in exactly once: O(L).

```python
--8<-- "dsa/u04_arrays.py:join"
```

## Characters are numbers

Each character has a code point. `ord` turns a character into its number and `chr` turns it back. Lowercase letters
are consecutive, so `ord(ch) - ord("a")` maps `"a"` to 0 through `"z"` to 25.

```pycon
>>> ord("a"), ord("b"), chr(99)
(97, 98, 'c')
>>> ord("z") - ord("a")
25
```

That gives a fast counter for lowercase text, an array of 26 numbers:

```python
--8<-- "dsa/u04_arrays.py:letter-counts"
```

Two words are anagrams exactly when their 26 counts are equal. A list of 26 numbers can also be turned into a tuple and
used as a dict key, which lesson 5.2 uses to group anagrams.

## Methods you'll use

```pycon
>>> s = "  the sky  is blue "
>>> s.split()                  # split on runs of whitespace, ignore ends
['the', 'sky', 'is', 'blue']
>>> " ".join(reversed(s.split()))
'blue is sky the'
>>> "racecar"[::-1]            # reversed copy, O(n)
'racecar'
>>> "a1B".isalnum(), "a".isalpha(), "7".isdigit(), "B".lower()
(True, True, True, 'b')
>>> list("abc")                # a mutable list of characters
['a', 'b', 'c']
```

When you need to change characters in place (reverse, swap), convert to a list, work on it, then `"".join(chars)`.

## Costs

| Operation | Cost (n = length) |
| --- | --- |
| `s[i]`, `len(s)` | O(1) |
| `s[i:j]`, `s[::-1]` | O(j − i), O(n): they copy |
| `a + b` | O(len(a) + len(b)) |
| `"".join(pieces)` | O(total length) |
| `s.split()`, `s.lower()`, `s.isalnum()` | O(n) |
| `sorted(s)` | O(n log n), returns a list of characters |

Slicing inside a loop is a common hidden cost: `s[i:]` in a loop over i is O(n²) in total.

## Common mistakes

- Building a string with `+=` inside a loop: use a list and `join`.
- Comparing case-insensitively without normalising: call `.lower()` once, not in every comparison.
- Using `s.split(" ")` when spaces repeat: it keeps empty strings (`"a  b".split(" ")` is `['a', '', 'b']`).
- Forgetting that `ord(ch) - ord("a")` only works for lowercase letters; check the problem's character set.

```pycon
>>> "a  b".split(" "), "a  b".split()
(['a', '', 'b'], ['a', 'b'])
```

## Practice

--8<-- "practice-4.2.md"

## Quick check

??? question "What does `''.join(sorted('listen')) == ''.join(sorted('silent'))` test, and what does it cost?"
    Whether the two words are anagrams, by sorting their letters: O(n log n). Comparing 26-slot counts does the same
    in O(n).

??? question "Why convert a string to a list before reversing it in place?"
    Strings are immutable; a list of characters can have items swapped. Join it back afterwards.

<div class="done-box" data-lesson="4.2"></div>
