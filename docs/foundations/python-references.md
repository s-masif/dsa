# 1.1 Python values, names and references

*Core · about 25 minutes · builds on basic Python*

**You already know** how to write variables, lists, loops and functions in Python.

**After this lesson you'll be able to** predict when two variables share the same object, which changes are visible
through both, and avoid the three bugs this causes most often in algorithm code.

## The problem

Here's a classic first attempt at making a 3 × 3 grid of zeros and setting one cell:

```pycon
>>> grid = [[0] * 3] * 3
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

One assignment changed three rows. To see why, you need one idea: **a Python variable is a name attached to an
object, not a box that holds a value.**

## The idea: names point at objects

Think of objects as things on a table and names as sticky labels. `a = [1, 2]` creates a list object and sticks the
label `a` on it. `b = a` does **not** copy the list; it sticks a second label, `b`, on the same object.

```pycon
>>> a = [1, 2]
>>> b = a
>>> b.append(3)
>>> a
[1, 2, 3]
>>> a is b
True
```

`is` asks "are these the same object?", while `==` asks "do these have equal contents?".

```pycon
>>> c = [1, 2, 3]
>>> a == c, a is c
(True, False)
```

### Changing an object versus moving a label

There are two very different things a line of code can do:

- **Mutate** an object: change it in place, such as `lst.append(x)`, `lst[i] = x`, `d[key] = v`, `s.add(x)`. Every
  name attached to that object sees the change.
- **Rebind** a name: `x = something`. This moves one label to another object. No other name is affected.

```pycon
>>> a = [1, 2]
>>> b = a
>>> b = b + [3]      # builds a NEW list and moves the label b to it
>>> a, b
([1, 2], [1, 2, 3])
>>> b = a
>>> b += [3]         # for lists, += mutates the existing object
>>> a
[1, 2, 3]
```

The last case surprises many people: for lists, `b += [3]` changes the list in place, so `a` sees it, while
`b = b + [3]` creates a new list.

### Mutable and immutable types

Some objects can't be changed at all; every "change" builds a new object.

| Immutable (can't change) | Mutable (can change in place) |
| --- | --- |
| `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `None` | `list`, `dict`, `set`, `collections.deque`, your own class instances |

With immutable objects, sharing is never a problem, because nobody can change the shared object:

```pycon
>>> s = "abc"
>>> t = s
>>> t += "d"         # strings cannot change, so this builds a new string
>>> s, t
('abc', 'abcd')
```

Dict keys and set members must be *hashable*, which for built-in types means immutable (lesson 5.1 explains why).
That's why a tuple can be a dict key but a list can't.

## Why the grid went wrong

`[0] * 3` makes one list `[0, 0, 0]`. Then `[row] * 3` makes a list holding **three references to that one row**.

```mermaid
flowchart TB
  G["grid"] --> L["[ref, ref, ref]"]
  L --> R["[0, 0, 0]"]
  L --> R
  L --> R
```

Setting `grid[0][0]` mutates that single row, which all three positions share. The fix builds a new row each time:

```pycon
>>> grid = [[0] * 3 for _ in range(3)]
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

The inner `[0] * 3` is fine because integers are immutable: sharing the same `0` object is harmless.

## Passing objects to functions

A function parameter is just another name attached to the caller's object. So a function **can mutate** what you pass
in, but **rebinding** the parameter has no effect outside.

```pycon
>>> def add_one(items):
...     items.append(1)      # mutates the caller's list
...
>>> def replace(items):
...     items = [99]         # only moves the local label
...
>>> data = []
>>> add_one(data); replace(data)
>>> data
[1]
```

In algorithm code this matters in two places:

1. **Backtracking** (lesson 16.1) builds one list step by step. When you save it as an answer, save a **copy**
   (`path[:]` or `list(path)`), or every saved answer will change when `path` changes later.
2. **Functions that "return a new list"** shouldn't secretly modify their input. Say in a comment if they do.

```pycon
>>> answers, path = [], []
>>> for x in [1, 2]:
...     path.append(x)
...     answers.append(path)        # bug: saves the same list twice
...
>>> answers
[[1, 2], [1, 2]]
>>> answers, path = [], []
>>> for x in [1, 2]:
...     path.append(x)
...     answers.append(path[:])     # saves a snapshot
...
>>> answers
[[1], [1, 2]]
```

## Copies: shallow and deep

- `lst[:]`, `list(lst)`, `lst.copy()`, `dict(d)`, `set(s)` make a **shallow copy**: a new outer object whose items are
  the same objects as before.
- `copy.deepcopy(x)` copies all the way down.

```pycon
>>> import copy
>>> grid = [[1, 2], [3, 4]]
>>> shallow = grid[:]
>>> deep = copy.deepcopy(grid)
>>> grid[0][0] = 9
>>> shallow[0][0], deep[0][0]
(9, 1)
```

For a grid of numbers, `[row[:] for row in grid]` is the usual way to copy it: new rows, and the numbers inside are
immutable so sharing them is safe.

## Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| `[[0] * m] * n` | All rows are the same row | `[[0] * m for _ in range(n)]` |
| Saving `path` instead of `path[:]` | All saved answers change later | Save a copy |
| `def f(x, seen=[])` | The default list is created once and shared by every call | Use `seen=None`, then `if seen is None: seen = []` |
| `if x is 5` or `if s is "abc"` | May work by accident, fails elsewhere | Use `==` for values; `is` only for `None` |

The mutable default is worth seeing once:

```pycon
>>> def remember(x, seen=[]):
...     seen.append(x)
...     return seen
...
>>> remember(1)
[1]
>>> remember(2)      # the same default list as before
[1, 2]
```

## When this matters

Every time you see a **nested list**, a **list saved inside a loop**, a **default argument**, or a function that
**receives a list and changes it**, stop and ask: *which objects are shared here?*

## Quick check

??? question "After `a = [1, 2]; b = a; a = a + [3]`, what's `b`?"
    `[1, 2]`. `a + [3]` builds a new list and moves the label `a` to it; `b` still points at the old list.

??? question "After `t = (1, [2]); t[1].append(3)`, what's `t`? Is that allowed if tuples are immutable?"
    `(1, [2, 3])`. The tuple can't change *which* objects it holds, but the list it holds is mutable and can change.
    (Such a tuple also can't be a dict key, because its contents could change.)

```pycon
>>> t = (1, [2])
>>> t[1].append(3)
>>> t
(1, [2, 3])
```

<div class="done-box" data-lesson="1.1"></div>
