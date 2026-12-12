# 1.3 The Python toolkit for interviews

*Core · about 60 minutes · builds on [1.1](python-references.md), [1.2](python-containers.md)*

Interview solutions in Python are short. One reason is that Python has many good tools built in. If you know about a dozen of them well, you get
two benefits:

- You do not need to write a heap or a binary search by hand when time is short.
- You avoid a few hidden traps. For example, Python's integer division rounds towards minus infinity, not towards zero.

This lesson is a guided tour of those tools. The test suite runs every example on this page. So what you see printed is what Python really prints.

You do not need to memorise everything now. Read it once. Then come back when a later lesson uses something that you have forgotten.

## Looping with less bookkeeping

- `enumerate` gives you the position and the item together. So you never need to write `range(len(...))` only to get an index.
- `zip` goes through several lists side by side. It stops at the end of the shortest list.

```python
>>> for i, ch in enumerate("abc"):
...     print(i, ch)
0 a
1 b
2 c
>>> list(zip([1, 2, 3], "xy"))
[(1, 'x'), (2, 'y')]
```

- `reversed` goes through a list backwards, without making a copy.
- `range(n - 1, -1, -1)` gives the indices from the end to the start.

You will use both often, for example to fill a dynamic-programming table from the right.

```python
>>> list(reversed([1, 2, 3]))
[3, 2, 1]
>>> list(range(4, -1, -1))
[4, 3, 2, 1, 0]
```

## Sorting with a key

- `sorted` returns a new sorted list. `.sort()` sorts the list in place.
- Both take a `key`: a function that says what to sort by.
- Tuples compare item by item. So a key that returns a tuple sorts by the first item. When the first items are equal, it uses the second item to
  decide the order.
- Put a minus sign on a number to sort by that number in descending order.

```python
>>> words = ["pear", "fig", "apple", "kiwi"]
>>> sorted(words, key=len)
['fig', 'pear', 'kiwi', 'apple']
>>> sorted(words, key=lambda w: (-len(w), w))
['apple', 'kiwi', 'pear', 'fig']
```

Python's sort is *stable*. This means that items that compare as equal keep their original order. That is why "pear" stays before "kiwi" in the first
result: both have length 4, and "pear" came first. Lesson 13.1 uses this property on purpose. Sorting costs O(n log n).

## Counting and grouping

`collections.Counter` counts the items of anything that you can loop over.

- `most_common(k)` gives the k largest counts.
- Two Counters are equal exactly when they hold the same counts. This is the anagram test from lesson 5.2.

```python
>>> from collections import Counter
>>> c = Counter("banana")
>>> c["a"], c["z"]
(3, 0)
>>> c.most_common(1)
[('a', 3)]
>>> Counter("listen") == Counter("silent")
True
```

In a Counter, a missing key reads as 0. There is no error.

`collections.defaultdict` makes this idea general. You give it a function that makes the starting value. When you use a missing key for the first time,
the defaultdict makes the key with that starting value. This is the usual way to put things into groups:

```python
>>> from collections import defaultdict
>>> groups = defaultdict(list)
>>> for w in ["eat", "tea", "tan"]:
...     groups["".join(sorted(w))].append(w)
>>> dict(groups)
{'aet': ['eat', 'tea'], 'ant': ['tan']}
```

## Queues: deque

A normal list is fast at the end and slow at the front: `pop(0)` shifts every other item, which is O(n). `collections.deque` is fast at both ends. So it is
the queue to use for breadth-first search (BFS, lesson 17.2 and Part V).

```python
>>> from collections import deque
>>> q = deque([1, 2])
>>> q.append(3)
>>> q.appendleft(0)
>>> q.popleft(), q.pop()
(0, 3)
>>> q
deque([1, 2])
```

## Heaps: heapq

`heapq` keeps a list in an order where `heap[0]` is always the *smallest* item.

- Pushing an item and popping the smallest item are O(log n).
- Python has only a *min-heap* (smallest on top). For a *max-heap* (largest on top), push the negatives of the values.
- When you push tuples, the heap orders them by the first item, then by the second. This is how you attach data to a priority.

```python
>>> import heapq
>>> h = []
>>> for x in [5, 1, 4]:
...     heapq.heappush(h, x)
>>> heapq.heappop(h), h[0]
(1, 4)
>>> maxh = [-x for x in [5, 1, 4]]
>>> heapq.heapify(maxh)
>>> -heapq.heappop(maxh)
5
>>> tasks = [(2, "write"), (1, "plan")]
>>> heapq.heapify(tasks)
>>> heapq.heappop(tasks)
(1, 'plan')
```

`heapify` changes a whole list into a heap in O(n). That is faster than n pushes, which cost O(n log n). Lessons 19.1 and 19.2 build on all of this.

## Binary search: bisect

`a` must be a sorted list. If you insert x into `a`, there can be several positions that keep `a` sorted.

- `bisect.bisect_left(a, x)` gives the first of those positions. This is the index of the first item that is ≥ x.
- `bisect.bisect_right(a, x)` gives the last of those positions. This is the index of the first item that is > x.

Both are O(log n). Lesson 12.2 explains them in full.

```python
>>> import bisect
>>> a = [1, 3, 3, 3, 8]
>>> bisect.bisect_left(a, 3), bisect.bisect_right(a, 3)
(1, 4)
>>> bisect.bisect_left(a, 4)
4
```

So the number of 3s in `a` is `bisect_right − bisect_left` = 4 − 1 = 3.

## Combinations and running totals: itertools

`itertools` has the building blocks for brute force: all combinations, all permutations, all products. (Lesson 16.1 shows how to write them yourself.)

`accumulate` gives running totals, which are *prefix sums* (lesson 8.1). `initial=0` adds a 0 at the start, which prefix-sum code usually needs.

```python
>>> from itertools import accumulate, combinations, permutations, product
>>> list(accumulate([3, 1, 4], initial=0))
[0, 3, 4, 8]
>>> list(combinations("abc", 2))
[('a', 'b'), ('a', 'c'), ('b', 'c')]
>>> len(list(permutations("abc")))
6
>>> list(product([0, 1], repeat=2))
[(0, 0), (0, 1), (1, 0), (1, 1)]
```

## Remembering results: functools.cache

Put `@cache` above a function. Then Python remembers the result for every argument that it has seen, and it never calculates the same call twice. With one
line, a slow recursive solution becomes *memoized* dynamic programming (lesson 27.1).

The arguments must be hashable: numbers, strings and tuples work, but lists do not.

```python
>>> from functools import cache
>>> @cache
... def fib(n):
...     return n if n < 2 else fib(n - 1) + fib(n - 2)
>>> fib(80)
23416728348467685
```

Deep recursion can reach Python's recursion limit, which is usually 1,000 calls deep. If the recursion is as deep as the input, for example 10⁴ levels, you
have two choices:

- raise the limit with `sys.setrecursionlimit`;
- or, more safely, write the solution again as a loop over a table (lesson 27.2).

## Numbers: infinity, division and big integers

When you look for a minimum, start with `float("inf")` (or `math.inf`). It means "larger than anything", and it compares correctly with every integer.

```python
>>> best = float("inf")
>>> best = min(best, 7)
>>> best
7
```

**Integer division rounds down, towards minus infinity.** It does not round towards zero. Java and C++ are different, and the difference is important for
negative numbers. Some problems say "truncate toward zero" (for example, Evaluate Reverse Polish Notation, lesson 10.1). Then use `int(a / b)` for values that
are not very large, or adjust the sign yourself. (`a / b` gives a float, so it can lose precision for very large values.)

```python
>>> 7 // 2, -7 // 2, int(-7 / 2)
(3, -4, -3)
>>> -7 % 3
2
>>> divmod(17, 5)
(3, 2)
```

The remainder has the same sign as the divisor. So `-7 % 3` is 2. This is useful: when n is positive, `x % n` is always a valid index into a list of length n,
even when x is negative.

Python integers never *overflow* (become too large to store). That is convenient. But it also means that problems written for 32-bit integers need checks that
you write yourself (lesson 30.1).

```python
>>> 2 ** 64
18446744073709551616
```

## Strings

- Strings cannot change in place. If you build a string with `+=` in a loop, Python can copy the whole string each time. So collect the pieces in a list and
  `join` them at the end.
- `ord` changes a character into a number, and `chr` changes a number back into a character. With them, each letter can have its own list index.

```python
>>> "-".join(["a", "b", "c"])
'a-b-c'
>>> "  two  words ".split()
['two', 'words']
>>> ord("c") - ord("a")
2
>>> chr(ord("a") + 25)
'z'
>>> "A1b!".isalnum(), "x".isalpha(), "7".isdigit()
(False, True, True)
```

## Small things that save lines

- `any` and `all` stop as soon as they know the answer.
- `min` and `max` take a `key`, and a `default` for an empty input.
- Slicing makes a copy, so `a[i:j]` costs O(j − i). Do not slice inside a loop that runs n times.
- `a[::-1]` is a reversed copy.

```python
>>> any(x > 3 for x in [1, 5, 2]), all(x > 0 for x in [1, 5, 2])
(True, True)
>>> max(["pear", "fig"], key=len), max([], default=0)
('pear', 0)
>>> "racecar" == "racecar"[::-1]
True
```

Build a grid of zeros with a comprehension. If you multiply a list of lists, you repeat the *same* inner list. This is the trap from lesson 1.1.

```python
>>> grid = [[0] * 3 for _ in range(2)]
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [0, 0, 0]]
```

Sometimes a helper function inside another function must change a variable of the outer function. This is common in depth-first search (DFS). Declare the
variable `nonlocal` in the helper. Without `nonlocal`, an assignment in the helper makes a new local variable instead.

```python
>>> def count_leaves(tree):
...     total = 0
...     def walk(node):
...         nonlocal total
...         if not node:
...             total += 1
...         for child in node:
...             walk(child)
...     walk(tree)
...     return total
>>> count_leaves([[], [[], []]])
3
```

## Mistakes people make

- **Using `list.pop(0)` as a queue.** It is O(n). Use `deque.popleft()`.
- **Expecting a max-heap.** `heapq` is only a min-heap. Use the negatives of the values.
- **Trusting `//` with negative numbers** when the problem wants truncation towards zero.
- **Memoizing a function that takes a list.** `@cache` needs hashable arguments. Pass a tuple, or an index into the list.
- **Building strings with `+=` in a long loop.** Collect the pieces and `join` them once.

## Check yourself

??? question "What do `bisect_left([1, 2, 2, 5], 2)` and `bisect_right([1, 2, 2, 5], 2)` return?"
    1 and 3. 1 is the first position where 2 could go. 3 is the position just after the last 2.

??? question "How do you pop the largest item from a heap in Python?"
    Store the negatives of the values. Pop the smallest, and change its sign back.

??? question "What is `-9 // 4` in Python, and what is it in Java?"
    Python rounds down, so the result is −3. Java truncates towards zero, so the result is −2.

??? question "Why does `[[0] * 3] * 2` give a broken grid?"
    It makes one inner list and puts it in the outer list twice. So a change to a cell in one row also changes the 'other' row (lesson 1.1).

<div class="done-box" data-lesson="1.3"></div>
