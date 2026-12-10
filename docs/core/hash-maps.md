# 5.1 Hash maps and sets

*Core · about 60 minutes · builds on [3.5](../foundations/modular-arithmetic.md), [4.1](arrays.md)*

If you had to name the single most useful tool in coding interviews, the hash map would be a strong candidate. Python
calls it a `dict`, and its close relative, the `set`, is a hash map that stores keys without values. Both answer one
question extremely quickly: *is this key here, and if so, what's stored with it?* A surprising number of problems turn
from slow to fast the moment you notice they're secretly asking that question over and over.

This lesson has two halves. In the first we open the box and see how a hash map finds a key almost instantly, because
knowing how it works tells you what it costs and when it can let you down. In the second we look at the ways hash maps
get used in problems, and work through three of them in full.

## The problem that motivates it

Here is Two Sum, probably the most famous interview problem there is. Given a list `nums` and a number `target`,
return the positions of two different items that add up to `target`. The direct solution tries every pair:

```python
--8<-- "dsa/u05_hashing.py:two-sum-brute"
```

That's O(n²). Now look at what the inner loop is really doing. For each position `j`, it asks one question: does the
value `target − nums[j]` appear somewhere earlier, and where? And it answers by scanning. If we could answer "is this
value here?" in O(1) instead of O(n), the whole algorithm would be O(n). That is exactly what a hash map is for.

## How a hash map finds a key

Arrays are fast because you can jump straight to slot i. A hash map makes *any* key behave like an index, in three
steps. First, a *hash function* turns the key into a whole number; Python's built-in `hash("cat")` does this. Second,
that number, taken modulo the number of slots, picks a slot, usually called a *bucket*: `hash(key) % len(buckets)`,
using the modular arithmetic of lesson 3.5. Third, the key and its value are stored in that bucket. To look the key up
later, you compute the same bucket and look only there.

Different keys can land in the same bucket. That's called a *collision*, and with more keys than buckets it's
unavoidable. The simplest fix is to let each bucket hold a short list of key-value pairs. As long as the buckets stay
short, a lookup only has to check a few pairs. Here is a small but complete hash map built that way:

```python
--8<-- "dsa/u05_hashing.py:hashmap"
```

To keep the buckets short, the map watches how full it is. When it holds more than twice as many pairs as it has
buckets, it doubles the number of buckets and re-inserts everything. That regrowth is expensive, but like a dynamic
array growing (lesson 2.3) it happens so rarely that the average cost per insertion stays O(1). The test suite checks
this class against Python's own `dict` on 5,000 random operations. Python's real `dict` handles collisions differently
(a method called open addressing, which looks for another free slot instead of keeping lists) and is written in C,
but its costs are the same in O-notation.

### Why keys must not change

The bucket is computed from the key's hash at the moment it's stored. If the key could change afterwards, its hash
would change too, and a later lookup would search the wrong bucket and find nothing. That's why Python refuses to use
a list as a dict key or set member, while tuples and strings are fine: they can't change (lesson 1.1). When you need a
list-like key, convert it with `tuple(...)`.

### What it costs, honestly

Looking up, inserting and deleting a key all take O(1) time *on average*. That average rests on one assumption: the
hash function spreads keys evenly over the buckets. For Python's built-in types it does, in practice, so interviews
accept "O(1) average" without argument. In the worst case, if every key landed in the same bucket, every lookup would
scan all of them, and the cost would be O(n). Building a map from n items is O(n) on average. The extra memory is O(n)
for n keys, which is the price you pay: a hash map trades memory for speed.

One more cost hides inside the "O(1)". Hashing a key means reading all of it, so looking up a string key of length L
costs O(L). For short keys this doesn't matter, but if your keys are long strings or big tuples, count it.

## Two Sum, solved

Walk through the list from left to right and remember every value you've seen so far, together with its position.
For each new value `x`, the partner you need is `target − x`, and a single dict lookup tells you whether it appeared
earlier.

<div class="stepper" data-trace="two-sum"></div>

```python
--8<-- "dsa/u05_hashing.py:two-sum"
```

Why does this find every answer? Because of the invariant (lesson 3.3) that at the start of step `j`, the map holds
every value in `nums[0:j]` with a position where it occurs. If a valid pair `(i, j)` with `i < j` exists, then at step
`j` the partner is already in the map, so the check finds it.

The order of the two lines inside the loop matters more than it looks. We check for the partner *before* storing `x`.
If we stored first, then with `nums = [3, 2, 4]` and `target = 6`, the 3 would find itself and we'd return `[0, 0]`.
The time is n steps of O(1) each on average, so O(n), with O(n) extra memory.

## The ways hash maps get used

Hash maps appear in problems in a handful of recognisable roles. Once you know the roles, you'll spot them quickly.

### Replacing an inner search

This is the Two Sum role. Whenever an inner loop scans for a value, ask whether a dict or set of what you've seen so
far could answer the same question in O(1). The pattern is "walk once, and for each item look up its complement,
partner or previous occurrence". It turns many O(n²) solutions into O(n) ones.

### Have I seen this before?

When you only need to know *whether* something appeared, not where, a set is enough. Detecting a duplicate is the
simplest example:

```python
--8<-- "dsa/u05_hashing.py:contains-duplicate"
```

The same role covers "first repeated character", "is there a cycle in this sequence of states", and "have I visited
this cell already" in the graph searches of lesson 21.

### Remembering a mapping

Sometimes the dict stores a relationship you need to stay consistent: this letter stands for that letter, this name
belongs to that group. The worked problem Isomorphic Strings below is a clean example, and it has a subtle twist: the
relationship has to be checked in both directions.

### Counting and grouping

A dict from a key to a count, or from a key to a list of items, is the subject of the next lesson. It's the same
structure in a different role, important enough to deserve its own lesson.

### Fast membership in a fixed collection

Finally, sometimes you put a whole collection into a set up front, just to be able to ask "is x in it?" quickly
later. Longest Consecutive Sequence below is the classic example, and it shows a neat way to avoid doing the same work
twice.

## Spotting it in a problem

Look for an inner loop that *searches*. Look for phrases like "have you seen", "first repeated", "any duplicate",
"complement", or "pair with a property" in an **unsorted** list. Look for an O(n) target when the obvious solution is
O(n²). All of these point to a dict or set.

There are also signs pointing the other way. If the input is sorted and you're asked for O(1) extra memory, two
pointers (lesson 6.1) are usually the intended answer. If you need the keys *in order*, such as the smallest key or
everything between two keys, a hash map can't help, because it keeps no order among its keys; you want sorting, a heap
or a sorted structure instead.

## Worked problems

### LeetCode 205 · Isomorphic Strings (Easy)

Two strings `s` and `t` of the same length are isomorphic if you can replace letters in `s` to get `t`, where every
copy of a letter is replaced by the same letter and no two different letters are replaced by the same letter. `"egg"`
and `"add"` are isomorphic (e→a, g→d). `"foo"` and `"bar"` are not, because both `o`s would have to become different
letters.

The first idea is a single dict from letters of `s` to letters of `t`: walk both strings together, record each pairing,
and fail if a letter of `s` is already paired with something else. That catches `"foo"`/`"bar"`. But try `"ab"` and
`"aa"`. The dict records a→a, then b→a, and never complains, yet two different letters have been sent to the same
letter, which the rules forbid. A one-way map only checks half the rule.

The fix is to keep a second dict going the other way, from letters of `t` back to letters of `s`, and check both on
every step. Then each letter of `s` has exactly one partner and each letter of `t` has exactly one partner, which is
precisely what "isomorphic" means.

```python
--8<-- "dsa/worked/l05_1.py:lc205"
```

`get(a, b) != b` is a compact way of saying "a is already mapped, and not to b". The time is O(n) and the extra memory
is O(number of distinct letters). The tests compare this function with a different characterisation of the same idea:
two strings are isomorphic exactly when, at every position, the letter there first appeared at the same position in
both strings.

### LeetCode 128 · Longest Consecutive Sequence (Medium)

Given an unsorted list `nums`, return the length of the longest run of consecutive whole numbers it contains, in any
order. For `[100, 4, 200, 1, 3, 2]` the answer is 4, for the run 1, 2, 3, 4. The problem asks for O(n) time, which
rules out sorting.

Put every number in a set, so that "is x present?" is O(1). The obvious next step is: for each number x, count upward
while x + 1, x + 2, … are present. That's correct, but it can be slow. On the input 1, 2, …, n, the count starting at 1
takes n steps, the count starting at 2 takes n − 1 steps, and so on, which is O(n²) altogether, because the same run is
walked again from every one of its members.

The fix is to only start counting from the *beginning* of a run. A number x is the beginning of a run exactly when x − 1
is not in the set. Every other number is skipped, because the run it belongs to will be counted from its start. Now
each number is visited by the counting loop at most once, as part of the single run it belongs to.

```python
--8<-- "dsa/worked/l05_1.py:lc128"
```

The outer loop runs once per distinct number and the inner `while` steps, added up over the whole run, visit each
number at most once more. That's O(n) time on average, with O(n) extra memory for the set. This "only start from the
beginning" idea is an amortized argument of the kind in lesson 2.3, and it's worth stating clearly in an interview,
because the nested loop looks like O(n²) at first glance. The tests check this against sorting and scanning.

### LeetCode 36 · Valid Sudoku (Medium)

Given a 9×9 Sudoku board, partly filled with digits (empty cells are `"."`), decide whether the filled cells follow the
rules: no digit repeats within a row, within a column, or within any of the nine 3×3 boxes. You don't have to solve the
puzzle or check that it can be solved.

This is the "have I seen this before?" role three times over. One clean way is to use a single set and describe each
filled cell by three facts, "digit d in row r", "digit d in column c", and "digit d in box (r // 3, c // 3)", stored as
tuples. If any of those facts is already in the set, a rule is broken. The expression `(r // 3, c // 3)` is the only
clever bit: integer division by 3 turns row numbers 0–8 into box rows 0–2, and the same for columns, so each of the
nine boxes gets its own pair of numbers.

```python
--8<-- "dsa/worked/l05_1.py:lc36"
```

The board always has 81 cells, so strictly speaking the time and memory are both O(1). The more useful statement is
that each cell is looked at once with O(1) work, so for an n×n board the method would be O(n²). Using tuples as set
keys works because tuples can't change. The tests compare this function with a direct check of all 27 groups on
random boards, as well as on the two boards in the problem statement.

## Mistakes people make

In Two Sum, storing before checking lets an item pair with itself. Writing `if d[key]:` to test whether a key exists
raises `KeyError` when it doesn't, and gives the wrong answer when the stored value is 0; use `key in d` or
`d.get(key)`. Lists can't be keys, so convert them with `tuple(...)`. Forgetting that the map grows with the input and
calling a hash solution "O(1) space" is a common slip in interviews. And a one-way map for a two-way relationship, as
in Isomorphic Strings, is a bug that passes most simple tests.

```pycon
>>> d = {"a": 0}
>>> "a" in d, d.get("b", "absent")
(True, 'absent')
>>> {(1, 2): "tuple keys work"}[(1, 2)]
'tuple keys work'
```

## Practice

--8<-- "practice-5.1.md"

## Check yourself

??? question "Why does Two Sum store `x` only after checking for its partner?"
    So the lookup only sees earlier positions. Otherwise, when `target` is twice `x`, `x` would match itself.

??? question "What's the worst-case time of the hash-based Two Sum, and when could it happen?"
    O(n²): if every value landed in the same bucket, each lookup would scan all earlier values. With built-in hashes
    this doesn't happen in practice, so we say O(n) on average.

??? question "In Longest Consecutive Sequence, why is the nested loop O(n) overall?"
    Counting only starts at numbers whose predecessor is missing, so each run is walked exactly once, from its start.
    Every number is stepped over by the inner loop at most once in total.

??? question "Why does Isomorphic Strings need two dicts?"
    One dict checks that each letter of `s` maps to only one letter. The second checks that no two letters of `s` map
    to the same letter of `t`, as with `"ab"` and `"aa"`.

## Follow-ups interviewers ask

??? question "What's the worst case of a hash map lookup, and when does it happen?"
    O(n), when many keys land in the same bucket. Good hash functions and resizing make that very unlikely in practice, which is why we say O(1) on
    average.

??? question "Can you solve Two Sum without extra memory?"
    Sort the values with their original indices and use two pointers from both ends (lesson 6.1). That's O(n log n) time and O(1) extra memory apart from
    the sort.

??? question "Why can't a list be a dictionary key?"
    A key must not change while it's in the map, or its hash would change and it couldn't be found. Lists can change, so they aren't hashable; use a tuple
    instead.
<div class="done-box" data-lesson="5.1"></div>
