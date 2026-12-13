# 1.1 Python values, names and references

*Core · about 30 minutes · builds on basic Python*

You already know how to write variables, lists, loops and functions in Python. This lesson is about something underneath all of them that
most tutorials skip: what a variable actually *is*. Getting this picture right prevents a whole class of bugs that show up again and again in
algorithm code, from grids where changing one cell changes a whole column, to backtracking searches where every saved answer mysteriously turns
out the same. By the end you'll be able to look at a line of code and say which objects are shared, and which changes will be visible elsewhere.

## A surprising grid

Here's a natural first attempt at making a 3 × 3 grid of zeros and setting one cell:

```pycon
>>> grid = [[0] * 3] * 3
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

One assignment changed three rows. To understand why, you need a single idea: a Python variable is a *name attached to an object*, not a box
that holds a value.

## The idea: names point at objects

Picture the objects as things on a table, and names as sticky labels. `a = [1, 2]` creates a list object and sticks the label `a` on it. Then
`b = a` does *not* copy the list. It sticks a second label, `b`, on the same object. Change the object through one label, and you'll see the
change through the other:

```pycon
>>> a = [1, 2]
>>> b = a
>>> b.append(3)
>>> a
[1, 2, 3]
>>> a is b
True
```

Python has two different questions for comparing things. `is` asks "are these the same object?", and `==` asks "do these have equal contents?".
Two separate lists can be equal without being the same object:

```pycon
>>> c = [1, 2, 3]
>>> a == c, a is c
(True, False)
```

### Changing an object versus moving a label

A line of code can do one of two very different things. It can *mutate* an object, changing it in place: `lst.append(x)`, `lst[i] = x`,
`d[key] = v`, `s.add(x)`. Every name attached to that object sees the change. Or it can *rebind* a name, with `x = something`, which moves one
label onto another object and affects no other name.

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

The last case surprises many people. For lists, `b += [3]` changes the list in place, so `a` sees it, while `b = b + [3]` builds a new list. They
look almost the same and behave differently.

### Objects that can't change

Some objects can't be changed at all, and every "change" to them builds a new object. Numbers, strings, tuples, `frozenset` and `None` are like
this; they're called *immutable*. Lists, dictionaries, sets, deques and instances of your own classes can be changed in place; they're *mutable*.

With immutable objects, sharing is never a problem, because nobody can change the shared object:

```pycon
>>> s = "abc"
>>> t = s
>>> t += "d"         # strings cannot change, so this builds a new string
>>> s, t
('abc', 'abcd')
```

This distinction also decides what can be a dictionary key or a set member. Keys must be *hashable*, which for built-in types means immutable.
Lesson 5.1 explains why: a hash map finds a key by a number computed from its contents, and if the contents could change, the key would be lost.
That's why a tuple can be a key and a list can't.

## Why the grid went wrong

Now the grid makes sense. `[0] * 3` makes one list, `[0, 0, 0]`. Then `[row] * 3` makes a list holding three references to *that one row*:

```mermaid
flowchart TB
  G["grid"] --> L["[ref, ref, ref]"]
  L --> R["[0, 0, 0]"]
  L --> R
  L --> R
```

Setting `grid[0][0]` mutates that single row, which all three positions share. The fix builds a fresh row each time, with a comprehension:

```pycon
>>> grid = [[0] * 3 for _ in range(3)]
>>> grid[0][0] = 1
>>> grid
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

The inner `[0] * 3` is fine. It also shares objects, three references to the same `0`, but integers are immutable, so sharing them is harmless.

## Passing objects to functions

A function's parameter is just another name attached to the caller's object. So a function *can* mutate what you pass in, and the caller will see
the change, but *rebinding* the parameter has no effect outside the function:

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

In algorithm code this matters in two places. The first is backtracking (lesson 16.1), which builds one list step by step and saves it whenever it's a
complete answer. If you save the list itself, every saved answer is the same object, and they'll all change as the search goes on. Save a *copy*,
with `path[:]` or `list(path)`:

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

The second is functions that are supposed to return a new list. If they change their input along the way, the caller gets a surprise. When a function
does change its input on purpose, say so in a comment.

## Copies: shallow and deep

`lst[:]`, `list(lst)`, `lst.copy()`, `dict(d)` and `set(s)` all make a *shallow* copy: a new outer object, whose items are the same objects as before. For a
list of numbers, that's a complete copy. For a list of lists, the outer list is new but the inner lists are shared. `copy.deepcopy(x)` copies all the way
down.

```pycon
>>> import copy
>>> grid = [[1, 2], [3, 4]]
>>> shallow = grid[:]
>>> deep = copy.deepcopy(grid)
>>> grid[0][0] = 9
>>> shallow[0][0], deep[0][0]
(9, 1)
```

For a grid of numbers, `[row[:] for row in grid]` is the usual way to copy: new rows, and the numbers inside are immutable, so sharing them is safe.
`deepcopy` works too, but it's slower and rarely needed.

## Mistakes people make

Four mistakes cover most of the trouble. Writing `[[0] * m] * n` makes every row the same row; use a comprehension. Saving `path` instead of `path[:]`
makes every saved answer change later. Writing a function with a mutable default, like `def f(x, seen=[])`, creates the default list *once*, when the
function is defined, and shares it between every call; use `seen=None` and create the list inside. And comparing values with `is`, as in `if x is 5`,
sometimes works by accident and fails elsewhere; use `==` for values and keep `is` for `None`.

The mutable default is worth seeing once, because it looks so innocent:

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

Whenever you see a **nested list**, a **list saved inside a loop**, a **default argument**, or a function that **receives a list and changes it**, stop and
ask: *which objects are shared here?* That one question prevents most of the bugs in this lesson.

## Check yourself

??? question "After `a = [1, 2]; b = a; a = a + [3]`, what's `b`?"
    `[1, 2]`. `a + [3]` builds a new list and moves the label `a` to it; `b` still points at the old list.

??? question "After `t = (1, [2]); t[1].append(3)`, what's `t`? Is that allowed if tuples are immutable?"
    `(1, [2, 3])`. The tuple can't change *which* objects it holds, but the list it holds is mutable and can change. (Such a tuple also can't be a dictionary
    key, because its contents could change.)

```pycon
>>> t = (1, [2])
>>> t[1].append(3)
>>> t
(1, [2, 3])
```

<div class="done-box" data-lesson="1.1"></div>
