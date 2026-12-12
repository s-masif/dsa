# 4.2 Strings in Python

*Core · about 50 minutes · builds on [1.1](../foundations/python-references.md), [4.1](arrays.md)*

A string looks like a list of characters. In many ways it also behaves like one: you can index it, slice it, loop over it and measure its length.
But there is one important difference, and almost every surprise about string speed comes from it: **a Python string can never change.** Lesson 1.1
called this *immutability*. When you "change" a string, Python builds a new one and leaves the old one as it was.

This lesson shows how to work comfortably with that rule:

- how to build long strings without copying them again and again by accident;
- how to treat characters as numbers, so that you can count and compare them quickly;
- which string methods interview problems use most.

Then it works through three classic string problems. Each one teaches a different way to walk through text.

## Building strings: collect the pieces, join once

You will see this loop in a lot of beginners' code:

```python
result = ""
for word in words:
    result += word.upper() + " "
```

**Why it can be slow.** `result` cannot change. So each `+=` can build a completely new string and copy everything built so far into it. The first copy
is short, but each copy is longer than the one before. For n pieces with a total length L, that can add up to approximately L × n character copies,
which is quadratic.

CPython, the standard Python, sometimes avoids this by extending the string in place without telling you. But do not rely on it. Other Pythons do not do
it, and small changes to your code can switch it off.

**The reliable habit.** Collect the pieces in a list, where appending is cheap. Then join them once at the end. `str.join` works in three steps:

1. it adds up the total length of the pieces;
2. it creates one string of exactly that size;
3. it copies each piece into that string once.

So the whole job is O(L).

```python
--8<-- "dsa/u04_arrays.py:join"
```

## Characters are numbers

Inside the computer, every character is a number called its *code point*.

- `ord` changes a character into its number.
- `chr` changes a number back into a character.

The lowercase letters have numbers that follow each other, from 97 for `"a"` to 122 for `"z"`. So `ord(ch) − ord("a")` maps `"a"` to 0, `"b"` to 1, and so on
up to `"z"` at 25.

```pycon
>>> ord("a"), ord("b"), chr(99)
(97, 98, 'c')
>>> ord("z") - ord("a")
25
```

That gives a very fast way to count the letters in lowercase text: a list of 26 numbers, one for each letter.

```python
--8<-- "dsa/u04_arrays.py:letter-counts"
```

How to use these counts:

- Two words are *anagrams* (the same letters in a different order) exactly when their 26 counts are equal.
- You can change a list of counts into a tuple and use it as a dictionary key. Lesson 5.2 uses this to group anagrams together.

A `Counter` does the same job for any characters at all, and it is only a little slower. The 26-slot list is still worth knowing: it is simple, and many
published solutions use it.

## Methods worth knowing well

A small number of methods cover most of what interview problems need:

- `split()`, with no argument, breaks a string at runs of whitespace. It ignores spaces at the ends.
- `" ".join(…)` puts pieces back together, with a space between them.
- Slicing with `[::-1]` makes a reversed copy.
- The `is…` family tells you what kind of character you have.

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

When a problem asks you to change characters in place (for example, to reverse or swap them), do three things:

1. change the string into a list;
2. work on the list;
3. join the list back into a string at the end.

**One method has a trap.** `split(" ")`, with an explicit space, does not treat a run of spaces as one separator. It splits at every single space, and it keeps
the empty strings between them:

```pycon
>>> "a  b".split(" "), "a  b".split()
(['a', '', 'b'], ['a', 'b'])
```

## What string operations cost

- **Indexing** `s[i]` and **`len(s)`** are O(1).
- **Everything that produces a new string must copy characters.** So its cost is the length of what it produces:
  - a slice `s[i:j]` costs O(j − i);
  - `s[::-1]` costs O(n);
  - `a + b` costs O(len(a) + len(b)).
- **Methods that look at every character**, such as `split`, `lower` and `isalnum` on a whole string, are O(n).
- **`sorted(s)`** is O(n log n). It returns a list of characters, not a string.

**The cost that catches people most often is slicing inside a loop.** `s[i:]` for every i looks harmless. But each slice copies up to n characters, so the loop is
O(n²) in total. When you only need to *look at* part of a string, work with indices, not slices.

## The kinds of string problems

In interviews, string problems mostly fall into a few families. Each family has its own habits.

**1. Walk through the text once and parse it.** Examples: split it into words, read numbers from the text, check a format. The tool is a careful loop over an
index, with an inner loop that skips a run of something (spaces, digits). Reverse Words below is the example.

**2. Compare several strings position by position.** Examples: common prefixes, checking that two strings differ in exactly one place. The habit here is to imagine
the strings lined up in columns, and to stop at the first column that disagrees. Longest Common Prefix below is the example.

**3. Count characters.** Examples: anagrams, "can this be rearranged into a palindrome?", "the first letter that appears only once". This uses the counting from
this lesson and from lesson 5.2.

**4. Treat a string as a number.** Examples: adding or multiplying numbers given as text, changing between number bases. These are really arithmetic problems.
Multiply Strings below shows how to do the arithmetic by hand.

**5. A string on the surface, a general technique underneath.** Palindromes use two pointers (lesson 6.1). Longest substrings use sliding windows (lessons 7.1 and
7.2). Searching for a pattern in text has its own algorithms (lesson 31.1).

## Worked problems

### LeetCode 14 · Longest Common Prefix (Easy)

Given a list of strings `strs`, return the longest *prefix* (start of a string) that they all share, or `""` if there is none. For `["flower","flow","flight"]`,
the answer is `"fl"`.

**The idea.** Imagine that you write the words under each other, aligned on the left, and read down the columns:

```text
f l o w e r
f l o w
f l i g h t
    ^ first column that disagrees
```

The common prefix is everything before the first column where the words disagree, or where the shortest word ends.

**The method.** Walk through the columns of the first word. For each column, check every other word. When one word is too short, or has a different letter, you
have found the end of the prefix.

```python
--8<-- "dsa/worked/l04_2.py:lc14"
```

What each important line does:

- `for i, ch in enumerate(first)`: column i, where the first word has the letter `ch`.
- `if i == len(word) or word[i] != ch`: this word ends here, or has another letter here. Either way, column i is the first column that does not agree.
- `return first[:i]`: the prefix is everything before column i.
- The last `return first`: every column of the first word agreed, so the whole first word is the prefix.

**Cost.** In the worst case, all the words are equal, and we look at every letter of every word. So the time is O(total number of letters). The extra memory is
O(1), apart from the answer.

**Two other methods are worth knowing:**

1. Sort the list, and compare only the first and the last words. Any prefix that those two share is also shared by every word sorted between them. But sorting
   needs O(n log n) string comparisons, and each comparison can look at many letters.
2. Take the common prefix of the first two words. Then take the common prefix of that result and the third word, and so on. That is the same amount of work as
   the column walk.

### LeetCode 151 · Reverse Words in a String (Medium)

Given a string `s`, return its words in reverse order, separated by single spaces. The input can have spaces at the ends, and several spaces between words.
None of those extra spaces may stay. For `"  hello world  "`, the answer is `"world hello"`.

**Say the one-line answer first.** In Python, the honest one-line answer is `" ".join(reversed(s.split()))`. In a real interview, say it first.

**Then be ready to parse by hand.** Interviewers often ask next: "how would you do it without `split`?" That really asks whether you can parse text by hand. It is
worth practising, because some problems have no built-in method that fits.

The hand-written version walks the string with one index, and repeats these steps until the end of the string:

1. Skip any spaces.
2. Remember where the word starts.
3. Walk forward until the next space or the end of the string.
4. If the index moved, the characters between the start and the index are a word. Save it.

```python
--8<-- "dsa/worked/l04_2.py:lc151"
```

What each important line does:

- The first inner `while` skips a run of spaces.
- `start = i` remembers where the word begins.
- The second inner `while` reads one word: it stops at the next space or at the end.
- `if start < i` makes sure that we really read a word. At the end of the string, after the last spaces, `start == i` and there is no word.
- `words.reverse()` and `" ".join(words)` put the words in reverse order, with exactly one space between them.

**Cost.** One of the inner loops looks at each character once. So the time is O(n), and the memory is O(n) for the words.

LeetCode's follow-up asks for O(1) extra memory in languages where strings can change. The trick there is to reverse the whole string, and then reverse each word
back. That is the same "reverse twice" idea as Rotate Array in lesson 4.1. In Python, strings cannot change, so that follow-up does not really apply.

### LeetCode 43 · Multiply Strings (Medium)

Given two whole numbers that are not negative, as strings `num1` and `num2`, return their product as a string. You must not convert the inputs directly to
integers.

**Why the rule exists.** In many languages, integers have a fixed size, and the product of two long numbers would not fit. Python's integers have no size limit, so
here the rule seems artificial. But the method that you must use is long multiplication, as taught in school, and it is worth getting right.

**The idea.** Long multiplication multiplies every digit of one number by every digit of the other. Then it adds the results in the correct columns.

**Where each product goes.** Count positions from the left, starting at 0. Then:

- the product of digit i of `num1` and digit j of `num2` belongs in position `i + j + 1` of the answer;
- anything carried goes to position `i + j`.

The answer has at most `m + n` digits (m and n are the lengths of the inputs). So we make that many slots, fill them from the right-hand end, and at the end remove
any leading zeros.

```python
--8<-- "dsa/worked/l04_2.py:lc43"
```

**A walk through `"12" × "34"`.** Here m = n = 2, so `digits` starts as `[0, 0, 0, 0]`:

| i (digit of num1) | j (digit of num2) | total | digits after the step |
| --- | --- | --- | --- |
| 1 ("2") | 1 ("4") | 0 + 2·4 = 8 | [0, 0, 0, 8] |
| 1 ("2") | 0 ("3") | 0 + 2·3 = 6 | [0, 0, 6, 8] |
| 0 ("1") | 1 ("4") | 6 + 1·4 = 10 | [0, 1, 0, 8] (write 0, carry 1) |
| 0 ("1") | 0 ("3") | 1 + 1·3 = 4 | [0, 4, 0, 8] |

The digits make `"0408"`. Remove the leading zero, and the answer is `"408"` = 12 × 34.

**Cost.** There are m × n digit products, so the time is O(m·n). The extra memory is O(m + n).

**The last line handles a tricky case.** If either number is `"0"`, every slot is 0. Removing the zeros leaves an empty string, so the function must return `"0"`
instead.

The tests compare this function with Python's own big-integer multiplication on random numbers of up to six digits, including zeros.

## Mistakes people make

- **Building strings with `+=` in a loop.** This is the classic mistake. In an interview, it costs you nothing to avoid it.
- **Calling `.lower()` inside every comparison** to compare without case. This repeats work. Change the text to lowercase once.
- **`split(" ")` with repeated spaces.** It keeps empty strings.
- **Using `ord(ch) − ord("a")` for characters that are not lowercase letters.** It only works for lowercase letters. Read the problem's character set before you use a
  26-slot list. If the problem says "printable ASCII" or "any Unicode", a `Counter` or a dictionary is safer.

## Practice

--8<-- "practice-4.2.md"

## Check yourself

??? question "What does `''.join(sorted('listen')) == ''.join(sorted('silent'))` test, and what does it cost?"
    It tests whether the two words are anagrams, by sorting their letters. That costs O(n log n). Comparing 26-slot counts does the same in O(n).

??? question "Why convert a string to a list before reversing it in place?"
    Strings cannot change. In a list of characters, you can swap the items. Join it back into a string afterwards.

??? question "In Multiply Strings, why does the product of digits i and j go to position i + j + 1?"
    Count from the left. Digit i of `num1` stands for 10 to the power (m − 1 − i), and digit j of `num2` stands for 10 to the power (n − 1 − j). Their product
    stands for 10 to the power (m + n − 2 − i − j). In an answer of m + n digits, that is position i + j + 1.

## Follow-ups interviewers ask

??? question "Why not build the answer with += in a loop?"
    Strings cannot change, so each += can make a new string and copy the old one. For a long result, that can add up to O(n²). Collect the pieces in a list and
    join them once, which is O(n).

??? question "Your solution splits and joins strings. Can you do Reverse Words in place?"
    Not with Python strings, which are immutable. With a list of characters, you can: reverse the whole list, then reverse each word, and remove the extra spaces
    with a read pointer and a write pointer (lesson 6.2).

??? question "How would you handle Unicode, not just ASCII?"
    Python strings are already sequences of Unicode code points, so indexing and comparisons work. A fixed list of 26 counts does not work, so use a Counter or a
    dict with characters as keys.
<div class="done-box" data-lesson="4.2"></div>
