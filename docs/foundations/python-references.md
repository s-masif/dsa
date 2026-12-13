# 1.1 Python values, names and references

*Core · about 30 minutes · builds on basic Python*

You already know how to write variables, lists, loops and functions in Python. This lesson is about something below all of them, which most
tutorials skip: what a variable really *is*.

When you have the right picture, you prevent a whole group of bugs that appear again and again in algorithm code. Two examples:

- a grid where you change one cell and a whole column changes;
- a backtracking search where all the saved answers are the same, for no clear reason.

At the end of this lesson, you can look at a line of code and say which objects are shared, and which changes will be visible in other places.

## A surprising grid

Here is a natural first attempt to make a 3 × 3 grid of zeros and set one cell:

```pycon
>>> grid = [[0] * 3] * 3
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

One assignment changed three rows. To understand why, you need one idea: a Python variable is a *name attached to an object*. It is not a box that
holds a value.

## The idea: names point at objects

Think of the objects as things on a table, and of names as sticky labels.

- `a = [1, 2]` makes a list object and puts the label `a` on it.
- `b = a` does *not* copy the list. It puts a second label, `b`, on the same object.

So if you change the object through one label, you see the change through the other label too:

```pycon
>>> a = [1, 2]
>>> b = a
>>> b.append(3)
>>> a
[1, 2, 3]
>>> a is b
True
```

Python has two different questions for comparing things:

- `is` asks: "are these the same object?"
- `==` asks: "do these have equal contents?"

Two separate lists can be equal but not the same object:

```pycon
>>> c = [1, 2, 3]
>>> a == c, a is c
(True, False)
```

### Changing an object versus moving a label

A line of code can do one of two very different things:

1. It can *mutate* an object, which means it changes the object in place. Examples: `lst.append(x)`, `lst[i] = x`, `d[key] = v`, `s.add(x)`. Every name
   attached to that object sees the change.
2. It can *rebind* a name, with `x = something`. This moves one label to another object. It has no effect on any other name.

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

The last case surprises many people. For lists, `b += [3]` changes the list in place, so `a` sees the change. But `b = b + [3]` builds a new list. The two
lines look almost the same, but they behave differently.

### Objects that can't change

Some objects cannot change at all. Every "change" to them builds a new object. Such objects are *immutable*. Numbers, strings, tuples, `frozenset` and `None`
are immutable.

Other objects can change in place. They are *mutable*. Lists, dictionaries, sets, deques and objects of your own classes are mutable.

With immutable objects, sharing is never a problem, because nobody can change the shared object:

```pycon
>>> s = "abc"
>>> t = s
>>> t += "d"         # strings cannot change, so this builds a new string
>>> s, t
('abc', 'abcd')
```

This difference also decides what can be a dictionary key or a member of a set. A key must be *hashable*. For the built-in types, an object is hashable when it is
immutable all the way down: a tuple of numbers is hashable, but a tuple that holds a list is not.

Lesson 5.1 explains why. A hash map finds a key with a number calculated from the key's contents. If the contents could change, that number could change, and the
map would lose the key. That is why a tuple of numbers can be a key, but a list cannot.

## Why the grid went wrong

Now the grid makes sense. It is built in two steps:

1. `[0] * 3` makes one list, `[0, 0, 0]`.
2. `[row] * 3` makes a list that holds three references to *that one row*.

```mermaid
flowchart TB
  G["grid"] --> L["[ref, ref, ref]"]
  L --> R["[0, 0, 0]"]
  L --> R
  L --> R
```

`grid[0][0] = 1` mutates that single row, and all three positions share it. The fix builds a new row each time, with a comprehension:

```pycon
>>> grid = [[0] * 3 for _ in range(3)]
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

The inner `[0] * 3` is safe. It also shares objects (three references to the same `0`), but integers are immutable, so sharing them does no harm.

## Passing objects to functions

A function's parameter is only another name attached to the caller's object. This has two results:

- A function *can* mutate the object that you pass in, and the caller sees the change.
- *Rebinding* the parameter has no effect outside the function.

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

In algorithm code, this is important in two places.

**Backtracking** (lesson 16.1) builds one list step by step and saves it each time it is a complete answer. If you save the list itself, every saved answer is
the same object, and all of them change as the search continues. Save a *copy* instead, with `path[:]` or `list(path)`:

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

**Functions that must return a new list.** If such a function changes its input on the way, the caller gets a surprise. When a function changes its input on
purpose, say so in a comment.

## Copies: shallow and deep

There are two kinds of copy:

- A *shallow* copy makes a new outer object, but the items inside are the same objects as before. `lst[:]`, `list(lst)`, `lst.copy()`, `dict(d)` and `set(s)` all
  make shallow copies.
- A *deep* copy copies everything, at every level. `copy.deepcopy(x)` makes a deep copy.

For a list of numbers, a shallow copy is a complete copy. For a list of lists, the outer list is new, but the inner lists are shared:

```pycon
>>> import copy
>>> grid = [[1, 2], [3, 4]]
>>> shallow = grid[:]
>>> deep = copy.deepcopy(grid)
>>> grid[0][0] = 9
>>> shallow[0][0], deep[0][0]
(9, 1)
```

For a grid of numbers, the usual way to copy is `[row[:] for row in grid]`. It makes new rows, and the numbers inside are immutable, so sharing them is safe.
`deepcopy` also works, but it is slower and you rarely need it.

## Mistakes people make

Four mistakes cause most of the trouble:

1. **`[[0] * m] * n`** makes every row the same row. Use a comprehension.
2. **Saving `path` instead of `path[:]`** makes every saved answer change later.
3. **A mutable default argument**, as in `def f(x, seen=[])`. Python makes the default list only *once*, when it defines the function, and all calls share it.
   Use `seen=None` and make the list inside the function.
4. **Comparing values with `is`**, as in `if x is 5`. It sometimes works by accident and fails in other places. Use `==` for values, and keep `is` for `None`.

The mutable default is worth seeing once, because it looks so harmless:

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

## Where this matters

Stop and ask *which objects are shared here?* whenever you see:

- a **nested list**;
- a **list saved inside a loop**;
- a **default argument**;
- a function that **receives a list and changes it**.

That one question prevents most of the bugs in this lesson.

## Check yourself

??? question "After `a = [1, 2]; b = a; a = a + [3]`, what's `b`?"
    `[1, 2]`. `a + [3]` builds a new list and moves the label `a` to it. `b` still points at the old list.

??? question "After `t = (1, [2]); t[1].append(3)`, what's `t`? Is that allowed if tuples are immutable?"
    `(1, [2, 3])`. The tuple cannot change *which* objects it holds. But the list inside it is mutable, so the list can change. (For the same reason, this tuple
    cannot be a dictionary key: its contents could change.)

```pycon
>>> t = (1, [2])
>>> t[1].append(3)
>>> t
(1, [2, 3])
```

<div class="done-box" data-lesson="1.1"></div>
