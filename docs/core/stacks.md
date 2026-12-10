# 10.1 Stacks

*Core · about 55 minutes · builds on [1.2](../foundations/python-containers.md), [4.1](arrays.md)*

Think about how you read a sentence with a bracket in it (like this one, which has (a second bracket) inside it). When
you reach a closing bracket, you know without thinking which opening bracket it closes: the most recent one that's still
open. You're keeping a mental pile of unfinished business, adding to the top when something opens and taking from the
top when something closes. That pile is a *stack*, and a surprising number of problems are about exactly that kind of
"most recent unfinished thing first" bookkeeping.

This lesson introduces the stack, shows that a Python list already is one, and walks through the main kinds of stack
problems: matching and nesting, evaluating expressions, going back along a path, and stacks that carry extra
information. The next two lessons build two more specialised tools on top of it, the queue and the monotonic stack.

## The idea: last in, first out

A stack is a pile where you only touch the top. You *push* an item onto the top, and you *pop* the top item off. The
item that comes off is always the one that went on most recently and is still there, which is why a stack is called
*last in, first out*. You can also *peek* at the top without removing it.

A Python list is a perfectly good stack. `append` pushes, `pop()` pops, and `stack[-1]` peeks, all in O(1), because they
all work at the end of the list (lesson 4.1). The one thing to remember is that popping or peeking at an empty list
raises an `IndexError`, so check `if stack` first whenever the stack might be empty.

## The first problem: matching brackets

Is a string of brackets like `{[()()]}` properly nested? Counting is not enough. `([)]` has one of each kind, opened
and closed, but it's wrong, because the `)` arrives while the most recent open bracket is a `[`. Each closing bracket
must match the most recent opening bracket that's still open, and "most recent still open" is exactly what the top of a
stack holds.

So: walk through the string. Push each opening bracket. For each closing bracket, the stack must not be empty and its
top must be the matching opener; pop it. At the end, the stack must be empty, otherwise some bracket was never closed.

<div class="stepper" data-trace="brackets"></div>

```python
--8<-- "dsa/u10_stacks.py:valid-brackets"
```

There are two separate ways to fail that people forget: a closing bracket arriving when the stack is already empty,
as in `())`, and opening brackets left over at the end, as in `((`. Each character is pushed and popped at most once,
so the time is O(n) and the stack can grow to O(n). The tests compare this function with a brute force that keeps
deleting `()`, `[]` and `{}` until nothing changes, on 3,000 random strings.

## The kinds of stack problems

### Matching and nesting

Brackets are the plainest example, but the same structure appears whenever things open and close in a nested way: HTML
tags, nested lists, function calls, and encoded strings like `3[a2[c]]`, which is the worked problem Decode String
below. The stack holds whatever was "in progress" when the inner thing opened, so that you can return to it when the
inner thing closes.

### Evaluating expressions

Stacks are how calculators and compilers evaluate expressions. The simplest form is *reverse Polish notation*, where an
operator comes after its two operands: `2 1 + 3 *` means (2 + 1) × 3. There are no brackets and no precedence rules to
worry about. Numbers are pushed; an operator pops two operands, combines them, and pushes the result.

```python
--8<-- "dsa/u10_stacks.py:rpn"
```

Two details cause most wrong answers here. The first pop is the *right* operand, because it was pushed last, which
matters for `−` and `/`. And many problems say that division "truncates toward zero", which is not what Python's `//`
does: `//` rounds toward negative infinity, so `-7 // 2` is −4 while truncation gives −3. `int(a / b)` truncates toward
zero.

```pycon
>>> -7 // 2, int(-7 / 2)
(-4, -3)
```

Ordinary expressions with brackets and precedence (`2 + 3 * (4 − 1)`) can be handled with two stacks, one for numbers and
one for operators, but that's beyond what most interviews ask; the reverse Polish version is the one to know well.

### Going back along a path

Whenever you move forward through something and sometimes need to undo the last step, a stack records the path. The
back button of a browser, the undo list of an editor, and `..` in a file path all work this way. The worked problem
Simplify Path below is the standard interview version.

### A stack that carries extra information

Sometimes you need to know something about the whole stack, such as its smallest item, at every moment. The trick is to
store that information *with each item when it's pushed*: alongside each value, store the minimum of the stack at the
moment it went on. Popping then automatically restores the previous minimum, with no searching. That's the worked
problem Min Stack below.

### Simulating recursion, and the monotonic stack

Two more uses get their own lessons. Every recursive function runs on a stack, the *call stack*, and any recursion can be
rewritten as a loop with an explicit stack, which is how deep tree searches avoid Python's recursion limit (lessons 14.1
and 17.1). And a stack that is kept in sorted order answers "what's the next larger item?" for every position in one
pass; that's the monotonic stack of lesson 10.3.

## Spotting it in a problem

The strongest signal is **nesting**: brackets, tags, nested structures, encodings with counts and brackets. Next is "the
**most recent** unmatched or unfinished item", **undo**, and **going back** a step. Expressions written in reverse Polish
notation are pure stack problems. And if you find yourself wanting to look at "the previous item that's still relevant",
which may not be the item just before, a stack is usually the answer.

## Worked problems

### LeetCode 155 · Min Stack (Medium)

Design a stack that supports `push`, `pop`, `top` and `getMin`, all in O(1) time. `getMin` returns the smallest item
currently on the stack.

A single variable `current_min` isn't enough, and seeing why is the whole problem. Push 5, then 2, then 7. The minimum
is 2. Now pop 7 and pop 2. The minimum should be 5 again, but `current_min` still says 2, and finding 5 would mean
searching the stack, which is O(n).

The fix is to remember the minimum *as it was at each height of the stack*. Each entry on the stack is a pair: the value
and the minimum of everything at or below it. Pushing computes the new pair's minimum from the value and the minimum of
the entry below. Popping removes a pair, and the entry now on top already knows the minimum of what's left.

```python
--8<-- "dsa/u10_stacks.py:min-stack"
```

Every operation is O(1), and the memory is O(n), two numbers per item. (Our method is called `get_min`, in Python
style; LeetCode's template calls it `getMin`.) A common variation keeps a second stack holding only the minimums, pushing
onto it only when a new value is less than or equal to the current minimum. It saves memory when the minimum rarely
changes, but the pair version is easier to get right. The tests replay the example from the problem, then compare the
class with one that simply calls `min` over a list, on random sequences of operations.

### LeetCode 71 · Simplify Path (Medium)

Given an absolute Unix-style file path, return its simplest form. A `.` means "this folder" and can be dropped. A `..`
means "go up one folder", and at the root it does nothing. Several slashes in a row count as one. Any other name,
including `...`, is an ordinary folder name. The result starts with one slash, has single slashes between folder names,
and no slash at the end. For `"/home//foo/"` the answer is `"/home/foo"`, and for `"/a/./b/../../c/"` it's `"/c"`.

Splitting on `/` turns the path into a list of parts. Repeated slashes and a trailing slash produce empty parts, which
we skip, along with `.`. What's left is a sequence of "go into folder X" and "go up", and the folders we're currently
inside form a stack: going into a folder pushes it, going up pops the last one. At the end, the stack, read from bottom
to top, is the simplified path.

```python
--8<-- "dsa/worked/l10_1.py:lc71"
```

Each part is pushed and popped at most once, so the time is O(n) for a path of length n, with O(n) memory. The cases
worth testing by hand are `"/../"` (going up at the root stays at the root, giving `"/"`), and `"/..."` (three dots
is a name, not a command). The tests compare the function with Python's own `posixpath.normpath`, which follows the same
rules for these inputs.

### LeetCode 394 · Decode String (Medium)

An encoded string uses `k[text]` to mean "text repeated k times", and these can be nested. Decode it. `"3[a]2[bc]"`
becomes `"aaabcbc"`, and `"3[a2[c]]"` becomes `"accaccacc"`. The counts can have more than one digit.

This is a nesting problem, so think about what you need to remember when a bracket opens. When you reach the `[` in
`3[a2[c]]` after the `a`, you're in the middle of building `"a"` for the outer bracket, and you're about to start a new
inner piece that will be repeated 2 times. So you push the pair ("the text I'd built so far", "how many times the new
piece repeats") and start an empty piece. When the matching `]` arrives, you pop that pair and combine: the text built
before, followed by the finished piece repeated. Then you carry on building the outer text.

```python
--8<-- "dsa/worked/l10_1.py:lc394"
```

The line `number = number * 10 + int(ch)` builds a multi-digit count one digit at a time, so `"12[a]"` gives 12 copies,
not 1 and then 2. The time is proportional to the length of the *output*, since that's how many characters get built,
and the stack holds one pair per open bracket. A recursive solution, which calls itself at each `[` and returns at each
`]`, is equally good and uses the call stack instead of an explicit one. The tests compare this function with a brute
force that repeatedly expands the innermost `k[text]` with a regular expression.

## Mistakes people make

Popping or peeking at an empty stack raises an error, so check first. Forgetting to check that the stack is empty at the
end accepts strings like `"(("`. In expression problems, popping the operands in the wrong order breaks subtraction and
division, and using `//` where the problem says "truncate toward zero" breaks negative results. And in Min Stack, keeping
one variable for the minimum loses the previous minimum after a pop.

## Practice

--8<-- "practice-10.1.md"

## Check yourself

??? question "Why can't a counter of open brackets replace the stack for three bracket types?"
    A counter knows how many brackets are open, but not which kinds and in what order, so it accepts `([)]`.

??? question "In Min Stack, why store the minimum with every item instead of in one variable?"
    After popping the current minimum, a single variable wouldn't know the previous one. Each stored pair remembers
    the minimum as it was at that height of the stack.

??? question "In Decode String, what exactly is pushed when a `[` is reached, and why?"
    The text built so far for the outer piece and the repeat count for the new inner piece. Both are needed again
    when the matching `]` arrives.

## Follow-ups interviewers ask

??? question "Can Valid Parentheses be done without a stack?"
    With only one kind of bracket, a counter is enough. With several kinds, you need to know which kind is open most recently, which is exactly what a
    stack stores.

??? question "How would you design Min Stack with less memory?"
    Push to the minimum stack only when the new value is less than or equal to the current minimum, and pop from it only when the popped value equals it.
    Equal values must be pushed so duplicates are handled.

??? question "How would you evaluate an expression with + and * and brackets, written normally?"
    Turn it into postfix with a stack of operators (the shunting-yard method) and then evaluate the postfix, or evaluate directly with two stacks, one for
    numbers and one for operators.
<div class="done-box" data-lesson="10.1"></div>
