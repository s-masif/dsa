# 1.3 The Python toolkit for interviews

*Core · about 60 minutes · builds on [1.1](python-references.md), [1.2](python-containers.md)*

Interview solutions in Python are short partly because the language comes with good tools built in. Knowing a dozen of them well saves you from
writing a heap or a binary search by hand under time pressure, and it also saves you from a few quiet traps, like Python's integer division
rounding towards minus infinity. This lesson is a guided tour. Every example on this page is run by the test suite, so what you see printed is what
Python really prints.

You don't need to memorise it all now. Read it once, then come back whenever a later lesson uses something you've forgotten.

## Looping with less bookkeeping

`enumerate` gives you the position and the item together, so you never write `range(len(...))` just to get an index. `zip` walks several lists side by
side and stops at the shortest.

```python
>>> for i, ch in enumerate("abc"):
...     print(i, ch)
0 a
1 b
2 c
>>> list(zip([1, 2, 3], "xy"))
[(1, 'x'), (2, 'y')]
```

`reversed` walks backwards without copying, and `range(n - 1, -1, -1)` gives the indices from the end. Both are common in DP tables filled from the right.

```python
>>> list(reversed([1, 2, 3]))
[3, 2, 1]
>>> list(range(4, -1, -1))
[4, 3, 2, 1, 0]
```

## Sorting with a key

`sorted` returns a new sorted list; `.sort()` sorts in place. Both take a `key`, a function that says what to sort by. Tuples compare item by item,
so a key that returns a tuple sorts by the first item, then breaks ties with the second. Put a minus sign on a number to sort it in descending order.

```python
>>> words = ["pear", "fig", "apple", "kiwi"]
>>> sorted(words, key=len)
['fig', 'pear', 'kiwi', 'apple']
>>> sorted(words, key=lambda w: (-len(w), w))
['apple', 'kiwi', 'pear', 'fig']
```

Python's sort is *stable*: items that compare equal keep their original order. That's why "pear" stays before "kiwi" in the first result. Lesson 13.1
uses this on purpose. Sorting costs O(n log n).

## Counting and grouping

`collections.Counter` counts anything you can loop over. `most_common(k)` gives the k largest counts. Two Counters compare equal exactly when they hold the
same counts, which is the anagram test from lesson 5.2.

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

A missing key in a Counter reads as 0, without an error. `collections.defaultdict` generalises that: give it a function that makes the starting value,
and missing keys are created on first use. It's the usual way to group things.

```python
>>> from collections import defaultdict
>>> groups = defaultdict(list)
>>> for w in ["eat", "tea", "tan"]:
...     groups["".join(sorted(w))].append(w)
>>> dict(groups)
{'aet': ['eat', 'tea'], 'ant': ['tan']}
```

## Queues: deque

A plain list is fast at the end and slow at the front: `pop(0)` shifts every other item, O(n). `collections.deque` is fast at both ends, so it's the queue for
BFS (lesson 17.2 and Part V).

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

`heapq` keeps a list arranged so that `heap[0]` is always the *smallest* item. Pushing and popping are O(log n). Python has only a min-heap; for a max-heap,
push the negatives. Pushing tuples orders by the first item, then the second, which is how you attach data to a priority.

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

`heapify` turns a whole list into a heap in O(n), faster than n pushes. Lessons 19.1 and 19.2 build on all of this.

## Binary search: bisect

`bisect.bisect_left(a, x)` finds the first position where x could go in the sorted list `a` and keep it sorted; `bisect_right` finds the last such position. So
`bisect_left` is the index of the first item ≥ x, and `bisect_right` the index of the first item > x. Both are O(log n). Lesson 12.2 explains them properly.

```python
>>> import bisect
>>> a = [1, 3, 3, 3, 8]
>>> bisect.bisect_left(a, 3), bisect.bisect_right(a, 3)
(1, 4)
>>> bisect.bisect_left(a, 4)
4
```

The number of 3s is `bisect_right − bisect_left` = 3.

## Combinations and running totals: itertools

`itertools` has the building blocks for brute force (lesson 16.1 shows how to write them yourself). `accumulate` gives running totals, which are prefix sums
(lesson 8.1); `initial=0` adds the leading zero that prefix-sum code usually wants.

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

Put `@cache` on a function, and Python remembers the result for every argument it has seen. That turns a slow recursive solution into memoized DP in one line
(lesson 27.1). The arguments must be hashable: numbers, strings and tuples work, lists don't.

```python
>>> from functools import cache
>>> @cache
... def fib(n):
...     return n if n < 2 else fib(n - 1) + fib(n - 2)
>>> fib(80)
23416728348467685
```

Deep recursion can hit Python's recursion limit (usually 1,000 calls deep). For recursion as deep as the input, say 10⁴ levels, either raise the limit with
`sys.setrecursionlimit`, or, safer, rewrite the solution as a loop over a table (lesson 27.2).

## Numbers: infinity, division and big integers

Use `float("inf")` (or `math.inf`) as "larger than anything" when looking for a minimum. It compares correctly with every integer.

```python
>>> best = float("inf")
>>> best = min(best, 7)
>>> best
7
```

**Integer division rounds down, towards minus infinity**, not towards zero. That differs from Java and C++, and it matters for negative numbers. If a problem
says "truncate toward zero" (Evaluate Reverse Polish Notation, lesson 10.1), use `int(a / b)` for small values, or adjust the sign yourself.

```python
>>> 7 // 2, -7 // 2, int(-7 / 2)
(3, -4, -3)
>>> -7 % 3
2
>>> divmod(17, 5)
(3, 2)
```

The remainder takes the sign of the divisor, so `-7 % 3` is 2, which is handy: `x % n` is always a valid index into a list of length n.

Python integers never overflow. That's convenient, but it means problems written for 32-bit integers need explicit checks (lesson 30.1).

```python
>>> 2 ** 64
18446744073709551616
```

## Strings

Strings can't be changed in place. Building one with `+=` in a loop can copy the whole string each time, so collect the pieces in a list and `join` them at
the end. `ord` and `chr` convert between characters and numbers, which gives a list index for each letter.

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

`any` and `all` stop as soon as the answer is known. `min` and `max` take a `key` and a `default` for empty input. Slicing copies, so `a[i:j]` costs O(j − i);
avoid slicing inside a loop that runs n times. And `a[::-1]` is a reversed copy.

```python
>>> any(x > 3 for x in [1, 5, 2]), all(x > 0 for x in [1, 5, 2])
(True, True)
>>> max(["pear", "fig"], key=len), max([], default=0)
('pear', 0)
>>> "racecar" == "racecar"[::-1]
True
```

A grid of zeros must be built with a comprehension. Multiplying a list of lists repeats the *same* inner list, the trap from lesson 1.1.

```python
>>> grid = [[0] * 3 for _ in range(2)]
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [0, 0, 0]]
```

To change a variable from an enclosing function inside a nested helper (common in DFS), declare it `nonlocal`. Without that, assigning to it creates a new local
variable instead.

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

**Using `list.pop(0)` as a queue.** It's O(n). Use `deque.popleft()`.

**Expecting a max-heap.** `heapq` is a min-heap only. Negate the values.

**Trusting `//` with negative numbers** when the problem expects truncation toward zero.

**Memoizing a function that takes a list.** `@cache` needs hashable arguments; pass a tuple, or an index into the list.

**Building strings with `+=` in a long loop.** Collect pieces and `join` once.

## Check yourself

??? question "What do `bisect_left([1, 2, 2, 5], 2)` and `bisect_right([1, 2, 2, 5], 2)` return?"
    1 and 3: the first position where 2 could go, and the position just after the last 2.

??? question "How do you pop the largest item from a heap in Python?"
    Store negated values, pop the smallest, and negate it back.

??? question "What is `-9 // 4` in Python, and what is it in Java?"
    Python rounds down: −3. Java truncates toward zero: −2.

??? question "Why does `[[0] * 3] * 2` give a broken grid?"
    It makes one inner list and puts it in the outer list twice, so changing a cell in one row changes the 'other' row too (lesson 1.1).

<div class="done-box" data-lesson="1.3"></div>
