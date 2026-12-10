# 4.2 Strings in Python

*Core · about 50 minutes · builds on [1.1](../foundations/python-references.md), [4.1](arrays.md)*

A string looks like a list of characters, and in many ways it behaves like one: you can index it, slice it, loop over
it and measure its length. But there is one important difference, and almost every performance surprise with strings
comes from it. A Python string can never change. Lesson 1.1 called this *immutability*. When you "change" a string,
Python builds a new one and leaves the old one as it was.

This lesson is about living comfortably with that rule. We'll see how to build long strings without accidentally
copying them over and over, how to treat characters as numbers so you can count and compare them quickly, and which
string methods interview problems lean on. Then we'll work through three classic string problems, each of which
teaches a different way of walking through text.

## Building strings: collect the pieces, join once

Here's a loop you'll see in a lot of beginners' code:

```python
result = ""
for word in words:
    result += word.upper() + " "
```

Because `result` can't change, each `+=` may build a brand-new string and copy everything built so far into it. The
first copy is short, but they get longer and longer. For n pieces of total length L, that can add up to something like
L × n character copies, which is quadratic. CPython, the standard Python, sometimes avoids this by quietly extending
the string in place, but you shouldn't rely on it: other Pythons don't do it, and small changes to the code can switch
it off.

The reliable habit is to collect the pieces in a list, where appending is cheap, and join them once at the end.
`str.join` first adds up the total length, creates one string of exactly that size, and copies each piece into it
once, so the whole job is O(L).

```python
--8<-- "dsa/u04_arrays.py:join"
```

## Characters are numbers

Underneath, every character is a number called its *code point*. `ord` turns a character into its number, and `chr`
turns a number back into a character. The lowercase letters have consecutive numbers, from 97 for `"a"` to 122 for
`"z"`, so `ord(ch) − ord("a")` maps `"a"` to 0, `"b"` to 1, and so on up to `"z"` at 25.

```pycon
>>> ord("a"), ord("b"), chr(99)
(97, 98, 'c')
>>> ord("z") - ord("a")
25
```

That gives a very fast way to count letters in lowercase text: a list of 26 numbers, one per letter.

```python
--8<-- "dsa/u04_arrays.py:letter-counts"
```

Two words are anagrams exactly when their 26 counts are equal. A list of counts can also be turned into a tuple and
used as a dictionary key, which is how lesson 5.2 groups anagrams together. A `Counter` does the same job for any
characters at all, at a small cost in speed; the 26-slot list is worth knowing because it's simple and shows up in
many published solutions.

## Methods worth knowing well

A handful of methods cover most of what interview problems need. `split()` with no argument breaks a string on runs
of whitespace and ignores spaces at the ends. `" ".join(…)` glues pieces back together. Slicing with `[::-1]` makes a
reversed copy. And the `is…` family tells you what kind of character you have.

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

When a problem asks you to change characters in place (reverse them, swap them), convert the string to a list,
work on the list, and join it back at the end.

One method has a trap in it. `split(" ")`, with an explicit space, does not treat a run of spaces as one separator. It
splits at every single space and keeps the empty strings in between:

```pycon
>>> "a  b".split(" "), "a  b".split()
(['a', '', 'b'], ['a', 'b'])
```

## What string operations cost

Indexing `s[i]` and `len(s)` are O(1). Everything that produces a new string has to copy characters, so its cost is
the length of what it produces: a slice `s[i:j]` costs O(j − i), `s[::-1]` costs O(n), and `a + b` costs O(len(a) +
len(b)). Methods that look at every character, such as `split`, `lower` and `isalnum` on a whole string, are O(n).
`sorted(s)` is O(n log n) and returns a list of characters, not a string.

The cost that catches people most often is slicing inside a loop. Writing `s[i:]` for every i looks innocent, but each
slice copies up to n characters, so the loop is O(n²) in total. When you only need to *look at* part of a string,
work with indices instead of slices.

## The kinds of string problems

String problems in interviews mostly fall into a few families, and each one has its own habits.

Some problems **walk through the text once and parse it**: splitting into words, reading numbers out of text,
checking a format. The tool is a careful index loop with an inner loop that skips a run of something (spaces, digits).
Reverse Words below is the example.

Some problems **compare several strings position by position**: common prefixes, checking that two strings differ
in one place. The habit here is to think of the strings as lined up in columns and to stop at the first column that
disagrees. Longest Common Prefix below is the example.

Some problems **count characters**: anagrams, "can this be rearranged into a palindrome", "the first unique letter".
That's the counting of this lesson and lesson 5.2.

Some problems **treat a string as a number**: adding or multiplying numbers given as text, converting between bases.
These are really arithmetic problems in disguise, and Multiply Strings below shows how to do the arithmetic by hand.

And some problems are **string problems on the surface but use a general technique underneath**: palindromes use two
pointers (lesson 6.1), longest substrings use sliding windows (lesson 7), and searching for a pattern has its own
algorithms (lesson 31.1).

## Worked problems

### LeetCode 14 · Longest Common Prefix (Easy)

Given a list of strings `strs`, return the longest prefix they all share, or `""` if there is none. For
`["flower","flow","flight"]` the answer is `"fl"`.

Imagine writing the words under each other, left-aligned, and reading down the columns. The common prefix is
everything up to the first column where the words disagree, or where the shortest word runs out. So we walk the
columns of the first word, and for each column check every other word. As soon as one word is too short or has a
different letter, we've found the end of the prefix.

```python
--8<-- "dsa/worked/l04_2.py:lc14"
```

In the worst case, when all the words are equal, we look at every letter of every word, so the time is O(total
number of letters) and the extra memory is O(1) apart from the answer. Two alternatives are worth knowing. You can
sort the list and compare only the first and last words, since any prefix shared by those two is shared by everything
sorted between them, but sorting needs O(n log n) string comparisons, each of which can look at
many letters. Or you can take the prefix of the first two
words, then the prefix of that with the third, and so on, which is the same amount of work as the column walk.

### LeetCode 151 · Reverse Words in a String (Medium)

Given a string `s`, return its words in reverse order, separated by single spaces. The input may have spaces at the
ends and several spaces between words, none of which should survive. For `"  hello world  "` the answer is
`"world hello"`.

In Python, the honest one-line answer is `" ".join(reversed(s.split()))`, and in a real interview you should say so
first. Interviewers often follow up by asking how you'd do it without `split`, which is really asking whether you can
parse text by hand. That's worth practising, because the same skill is needed for problems where no built-in method
fits.

The hand-written version walks the string with one index. First skip any spaces. Then remember where the word starts
and walk forward until the next space or the end. If we moved at all, the characters in between are a word. Repeat
until the end of the string.

```python
--8<-- "dsa/worked/l04_2.py:lc151"
```

Each character is looked at once by one of the inner loops, so the time is O(n) and the memory O(n) for the words.
LeetCode's follow-up asks for O(1) extra memory in languages where strings can be changed. The trick there is to
reverse the whole string and then reverse each word back, the same "reverse twice" idea as Rotate Array in lesson 4.1.
In Python, where strings can't change, that follow-up doesn't really apply.

### LeetCode 43 · Multiply Strings (Medium)

Given two non-negative whole numbers as strings, `num1` and `num2`, return their product as a string. You must not
convert the inputs directly to integers.

The rule against conversion makes sense when you remember that in many languages integers have a fixed size and the
product of two long numbers wouldn't fit. Python's integers have no size limit, so the restriction feels artificial
here, but the method you're being asked for is long multiplication, as taught in school, and it's worth getting right.

Long multiplication multiplies every digit of one number by every digit of the other and adds the results in the right
columns. Counting positions from the left, starting at 0, the product of digit i of `num1` and digit j of `num2` belongs
in position `i + j + 1` of the answer, and anything carried over goes to position `i + j`. The answer has at most
`m + n` digits, so we allocate that many slots, fill them from the right-hand end, and finally strip any leading zeros.

```python
--8<-- "dsa/worked/l04_2.py:lc43"
```

There are m × n digit products, so the time is O(m·n) and the extra memory O(m + n). The last line handles a sneaky
case. If either number is `"0"`, every slot is 0, stripping the zeros leaves an empty string, and we must return
`"0"` instead. The tests compare this function with Python's own big-integer multiplication on random numbers with up
to six digits, including zeros.

## Mistakes people make

Building strings with `+=` in a loop is the classic one, and in an interview it's the kind of thing that costs you
nothing to avoid. Comparing text case-insensitively by calling `.lower()` inside every comparison is wasteful; lower it
once. `split(" ")` with repeated spaces keeps empty strings. And `ord(ch) − ord("a")` only works for lowercase letters,
so read the problem's character set before using a 26-slot list. "Printable ASCII" or "any Unicode" means a `Counter`
or a dictionary is the safer choice.

## Practice

--8<-- "practice-4.2.md"

## Check yourself

??? question "What does `''.join(sorted('listen')) == ''.join(sorted('silent'))` test, and what does it cost?"
    Whether the two words are anagrams, by sorting their letters: O(n log n). Comparing 26-slot counts does the same
    in O(n).

??? question "Why convert a string to a list before reversing it in place?"
    Strings can't change. A list of characters can have its items swapped. Join it back into a string afterwards.

??? question "In Multiply Strings, why does the product of digits i and j go to position i + j + 1?"
    Counting from the left, digit i of `num1` stands for 10 to the power (m − 1 − i), and digit j of `num2` for 10 to
    the power (n − 1 − j). Their product stands for 10 to the power (m + n − 2 − i − j), which is position
    i + j + 1 in an answer of m + n digits.

## Follow-ups interviewers ask

??? question "Why not build the answer with += in a loop?"
    Strings can't be changed, so each += may make a new string and copy the old one, which can add up to O(n²) for a long result. Collect the pieces in a
    list and join them once, O(n).

??? question "Your solution splits and joins strings. Can you do Reverse Words in place?"
    Not with Python strings, which are immutable. With a list of characters you can: reverse the whole list, then reverse each word, and squeeze out extra
    spaces with a read and a write pointer (lesson 6.2).

??? question "How would you handle Unicode, not just ASCII?"
    Python strings are already sequences of Unicode code points, so indexing and comparisons work. A fixed list of 26 counts won't, so use a Counter or
    dict keyed by character.
<div class="done-box" data-lesson="4.2"></div>
