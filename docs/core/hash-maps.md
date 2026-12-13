# 5.1 Hash maps and sets

*Core · about 60 minutes · builds on [3.5](../foundations/modular-arithmetic.md), [4.1](arrays.md)*

If you had to name the most useful tool in coding interviews, the hash map would be a strong candidate. Python calls it a `dict`. Its close relative,
the `set`, is a hash map that stores keys without values.

Both answer one question extremely quickly: *is this key here, and if it is, what is stored with it?* Many problems change from slow to fast as soon as
you see that they ask that question again and again.

This lesson has two halves:

1. First we open the box and see how a hash map finds a key almost immediately. When you know how it works, you know what it costs and when it can fail.
2. Then we look at the ways in which problems use hash maps, and work through three problems in full.

## The problem that motivates it

Here is Two Sum, probably the most famous interview problem. You get a list `nums` and a number `target`. Return the positions of two different items that
add up to `target`.

The direct solution tries every pair:

```python
--8<-- "dsa/u05_hashing.py:two-sum-brute"
```

That is O(n²). Now look at what the inner loop really does. For each position `j`, it asks one question: *does the value `target − nums[j]` appear somewhere
earlier, and where?* It answers that question by scanning.

If we could answer "is this value here?" in O(1) instead of O(n), the whole algorithm would be O(n). That is exactly what a hash map is for.

## How a hash map finds a key

Arrays are fast because you can jump directly to slot i (lesson 4.1). A hash map makes *any* key behave like an index. It does this in three steps:

1. **Hash the key.** A *hash function* changes the key into a whole number. Python's built-in `hash("cat")` does this.
2. **Choose a slot.** That number, modulo the number of slots, chooses a slot. A slot is usually called a *bucket*. In code: `hash(key) % len(buckets)`, with
   the modular arithmetic of lesson 3.5.
3. **Store the pair.** The key and its value are stored in that bucket.

To look up the key later, you calculate the same bucket and look only there.

**Collisions.** Different keys can land in the same bucket. That is called a *collision*. When there are more keys than buckets, collisions cannot be avoided.
The simplest fix is to let each bucket hold a short list of key-value pairs. If the buckets stay short, a lookup only checks a few pairs.

Here is a small but complete hash map that works this way:

```python
--8<-- "dsa/u05_hashing.py:hashmap"
```

**Keeping the buckets short.** The map watches how full it is. When it holds more than twice as many pairs as it has buckets, it doubles the number of buckets
and inserts everything again. That regrowth is expensive. But, like the growth of a dynamic array (lesson 2.3), it happens so rarely that the average cost of
each insertion stays O(1).

The test suite checks this class against Python's own `dict` on 5,000 random operations.

Python's real `dict` handles collisions differently. It uses a method called *open addressing*: instead of keeping lists, it looks for another free slot. It is
also written in C. But its costs are the same in O-notation.

### Why keys must not change

The bucket is calculated from the key's hash at the moment when the key is stored. If the key could change later, its hash would also change. A later lookup
would then search the wrong bucket and find nothing.

That is why Python does not let you use a list as a dict key or a set member. Tuples and strings are fine, because they cannot change (lesson 1.1). When you need
a key that is like a list, change it with `tuple(...)`.

### What it costs, honestly

- **Lookup, insertion and deletion** of a key all take O(1) time *on average*.
- **That average rests on one assumption:** the hash function spreads the keys evenly over the buckets. For Python's built-in types it does, in practice. So
  interviews accept "O(1) average" without an argument.
- **The worst case:** if every key landed in the same bucket, every lookup would scan all of them. The cost would then be O(n).
- **Building a map** from n items is O(n) on average.
- **Memory:** the extra memory is O(n) for n keys. That is the price: a hash map uses memory to get speed.

One more cost hides inside the "O(1)". To hash a key, Python must read all of it. So looking up a string key of length L costs O(L). For short keys this is
not important. If your keys are long strings or big tuples, count it.

## Two Sum, solved

Walk through the list from left to right. Remember every value that you have seen so far, with its position. For each new value `x`, the partner that you need is
`target − x`. One dict lookup tells you whether that partner appeared earlier.

<div class="stepper" data-trace="two-sum"></div>

```python
--8<-- "dsa/u05_hashing.py:two-sum"
```

What each important line does:

- `index_of` maps each value seen so far to the position where we saw it.
- `need = target - x`: the partner that would complete the pair with `x`.
- `if need in index_of`: one O(1) lookup replaces the whole inner loop of the brute force.
- `index_of[x] = j` comes *after* the check. The reason is below.

A walk through `nums = [3, 2, 4]`, `target = 6`:

| j | x | need | index_of before the check | result |
| --- | --- | --- | --- | --- |
| 0 | 3 | 3 | {} | not found; store 3 → 0 |
| 1 | 2 | 4 | {3: 0} | not found; store 2 → 1 |
| 2 | 4 | 2 | {3: 0, 2: 1} | found at position 1: return [1, 2] |

**Why it finds every answer.** It keeps an invariant (lesson 3.3): at the start of step `j`, the map holds every value in `nums[0:j]`, each with a position where it
occurs. Suppose a valid pair `(i, j)` with `i < j` exists. Then at step `j`, the partner `nums[i]` is already in the map, so the check finds it.

**Why the order of the two lines is important.** We check for the partner *before* we store `x`. Suppose we stored first. Then in the walk above, at j = 0, the 3
would find itself, and we would return `[0, 0]`. That is wrong: the two positions must be different.

**Cost.** n steps of O(1) each on average, so O(n) time, with O(n) extra memory.

## The ways hash maps get used

In problems, hash maps play a small number of roles that you can learn to recognise. When you know the roles, you will see them quickly.

### Replacing an inner search

This is the Two Sum role. Whenever an inner loop scans for a value, ask: could a dict or set of the items seen so far answer the same question in O(1)?

The pattern is: "walk once, and for each item, look up its complement, its partner or its earlier occurrence". It changes many O(n²) solutions into O(n) ones.

### Have I seen this before?

When you only need to know *whether* something appeared, and not where, a set is enough. Finding a duplicate is the simplest example:

```python
--8<-- "dsa/u05_hashing.py:contains-duplicate"
```

The same role covers "the first repeated character", "is there a cycle in this series of states?", and "have I already visited this cell?" in the graph searches
of lesson 21.2.

### Remembering a mapping

Sometimes the dict stores a relationship that must stay consistent. Examples: this letter stands for that letter; this name belongs to that group. The worked
problem Isomorphic Strings below is a clean example. It has a subtle twist: you must check the relationship in both directions.

### Counting and grouping

A dict from a key to a count, or from a key to a list of items, is the subject of the next lesson. It is the same structure in a different role, and it is
important enough to have its own lesson.

### Fast membership in a fixed collection

Sometimes you put a whole collection into a set at the start, only so that you can ask "is x in it?" quickly later. Longest Consecutive Sequence below is the
classic example. It also shows a clever way to avoid doing the same work twice.

## Spotting it in a problem

These signs point to a dict or a set:

- an inner loop that *searches*;
- words like "have you seen", "first repeated", "any duplicate", "complement", or "pair with a property", in an **unsorted** list;
- an O(n) target, when the obvious solution is O(n²).

Some signs point the other way:

- **The input is sorted, and the problem asks for O(1) extra memory.** Then two pointers (lesson 6.1) are usually the intended answer.
- **You need the keys *in order***, for example the smallest key, or all keys between two values. A hash map cannot help, because it keeps no order among its keys.
  Use sorting, a heap, or a sorted structure instead.

## Worked problems

### LeetCode 205 · Isomorphic Strings (Easy)

Two strings `s` and `t` of the same length are *isomorphic* if you can replace letters in `s` to get `t`, with two rules:

- every copy of a letter is replaced by the same letter;
- no two different letters are replaced by the same letter.

`"egg"` and `"add"` are isomorphic (e→a, g→d). `"foo"` and `"bar"` are not, because the two `o`s would have to become different letters.

**The first idea, and why it fails.** Use one dict from letters of `s` to letters of `t`. Walk both strings together, record each pair, and fail if a letter of `s`
is already paired with something else. That catches `"foo"`/`"bar"`.

But try `"ab"` and `"aa"`. The dict records a→a, then b→a, and it never complains. Yet two different letters were sent to the same letter, which the rules forbid.
A map in one direction checks only half of the rule.

**The fix.** Keep a second dict in the other direction, from letters of `t` back to letters of `s`. Check both at every step. Then each letter of `s` has exactly one
partner, and each letter of `t` has exactly one partner. That is exactly what "isomorphic" means.

```python
--8<-- "dsa/worked/l05_1.py:lc205"
```

What the key line does: `s_to_t.get(a, b) != b` is a short way to say "a is already mapped, and not to b". If `a` is not in the dict yet, `get` returns `b`, so the
test is false and nothing fails. The second test, on `t_to_s`, does the same in the other direction.

**Cost.** O(n) time, and O(number of different letters) extra memory.

The tests compare this function with a different description of the same idea: two strings are isomorphic exactly when, at every position, the letter there first
appeared at the same position in both strings.

### LeetCode 128 · Longest Consecutive Sequence (Medium)

Given an unsorted list `nums`, return the length of the longest run of consecutive whole numbers that it contains, in any order. For `[100, 4, 200, 1, 3, 2]`, the
answer is 4, for the run 1, 2, 3, 4. The problem asks for O(n) time, so sorting is not allowed.

**Step 1: a set.** Put every number in a set, so that "is x present?" is O(1).

**Step 2: the obvious idea, and its problem.** For each number x, count upwards while x + 1, x + 2, … are present. That is correct, but it can be slow. Take the input
1, 2, …, n. The count that starts at 1 takes n steps. The count that starts at 2 takes n − 1 steps. And so on. That is O(n²) in total, because the same run is walked
again from every one of its members.

**Step 3: the fix.** Only start counting at the *beginning* of a run. A number x is the beginning of a run exactly when x − 1 is not in the set. Skip every other
number, because its run will be counted from its start.

```python
--8<-- "dsa/worked/l05_1.py:lc128"
```

What each important line does:

- `present = set(nums)` makes membership checks O(1), and removes duplicates.
- `if x - 1 in present: continue` skips every number that is not the start of a run.
- The `while` loop counts the run upwards from its start.

**Why it is O(n), even with a loop inside a loop.** The outer loop runs once for each different number. The inner `while` runs only from the start of each run, and
each run is walked once. So, over the whole run of the program, the inner loop visits each number at most once. That is O(n) time on average, with O(n) extra memory
for the set.

This "start only from the beginning" idea is an amortized argument, like those in lesson 2.3. In an interview, state it clearly, because the nested loop looks like
O(n²) at first. The tests check this function against sorting and scanning.

### LeetCode 36 · Valid Sudoku (Medium)

You get a 9×9 Sudoku board, partly filled with digits. Empty cells are `"."`. Decide whether the filled cells obey the rules: no digit repeats in a row, in a column,
or in any of the nine 3×3 boxes. You do not have to solve the puzzle, or check that it can be solved.

**The idea.** This is the "have I seen this before?" role, three times. Use one set, and describe each filled cell with three facts:

- "digit d in row r";
- "digit d in column c";
- "digit d in box (r // 3, c // 3)".

Store each fact as a tuple. If any of those facts is already in the set, a rule is broken.

**The one clever part** is `(r // 3, c // 3)`. Integer division by 3 changes the row numbers 0–8 into box rows 0–2, and the same for columns. So each of the nine
boxes gets its own pair of numbers. For example, the cell in row 4, column 7 is in box (1, 2).

```python
--8<-- "dsa/worked/l05_1.py:lc36"
```

**Cost.** The board always has 81 cells, so the time and memory are both O(1), strictly speaking. A more useful statement: each cell is looked at once, with O(1)
work, so for an n×n board the method would be O(n²).

Tuples work as set keys because they cannot change. The tests compare this function with a direct check of all 27 groups on random boards, and also on the two
boards in the problem statement.

## Mistakes people make

- **In Two Sum, storing before checking.** That lets an item pair with itself.
- **Writing `if d[key]:` to test whether a key exists.** It raises `KeyError` when the key is missing, and it gives the wrong answer when the stored value is 0. Use
  `key in d` or `d.get(key)`.
- **Using a list as a key.** Lists cannot be keys. Change them with `tuple(...)`.
- **Calling a hash solution "O(1) space".** The map grows with the input. This is a common slip in interviews.
- **A one-way map for a two-way relationship**, as in Isomorphic Strings. This bug passes most simple tests.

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
    So that the lookup sees only earlier positions. Otherwise, when `target` is twice `x`, `x` would match itself.

??? question "What's the worst-case time of the hash-based Two Sum, and when could it happen?"
    O(n²). That happens if every value lands in the same bucket, because then each lookup scans all earlier values. With the built-in hashes, this does not happen
    in practice, so we say O(n) on average.

??? question "In Longest Consecutive Sequence, why is the nested loop O(n) overall?"
    Counting starts only at numbers whose predecessor is missing. So each run is walked exactly once, from its start. In total, the inner loop steps over every
    number at most once.

??? question "Why does Isomorphic Strings need two dicts?"
    One dict checks that each letter of `s` maps to only one letter. The second dict checks that no two letters of `s` map to the same letter of `t`, as with
    `"ab"` and `"aa"`.

## Follow-ups interviewers ask

??? question "What's the worst case of a hash map lookup, and when does it happen?"
    O(n), when many keys land in the same bucket. Good hash functions and resizing make that very unlikely in practice. That is why we say O(1) on average.

??? question "Can you solve Two Sum without extra memory?"
    Not if you must return the original positions. Sorting changes the positions, so you must keep (value, index) pairs, which is O(n) memory. Then two pointers
    from both ends (lesson 6.1) find the pair, for O(n log n) time in total. If the problem only asks for the two values, you can sort the list in place and use two
    pointers with O(1) extra memory (apart from what the sort itself uses).

??? question "Why can't a list be a dictionary key?"
    A key must not change while it is in the map. Otherwise its hash would change, and the map could not find it. Lists can change, so they are not hashable. Use a
    tuple instead.
<div class="done-box" data-lesson="5.1"></div>
