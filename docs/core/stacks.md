# 10.1 Stacks

*Core · about 30 minutes · builds on [4.1](arrays.md)*

**You already know** that appending to and popping from the end of a Python list are O(1).

**After this lesson you'll be able to** recognise problems where the most recent unfinished item must be handled
first, and solve them with a stack: matching brackets, evaluating expressions, undo, and keeping a running minimum.

## The problem

Is a string of brackets like `{[()()]}` properly nested? Counting isn't enough: `([)]` has balanced counts but is
wrong. Each closing bracket must match **the most recent opening bracket that's still open**.

## The idea: last in, first out

A **stack** is a pile: you add (**push**) on top and remove (**pop**) from the top. The item you get back is always the
most recently added one still there. That's just what "the most recent unfinished thing" needs.

A Python list is a stack: `append` pushes, `pop()` pops, `stack[-1]` peeks. All are O(1).

<div class="stepper" data-trace="brackets"></div>

```python
--8<-- "dsa/u10_stacks.py:valid-brackets"
```

Two separate failure cases are easy to forget: a closer arriving when the stack is **empty**, and openers **left
over** at the end. We compared this function with a "repeatedly delete `()`, `[]`, `{}`" brute force on 3,000
random strings.

**Time and memory:** each character is pushed and popped at most once: **O(n) time, O(n) space.**

## Evaluating an expression

In **reverse Polish notation** an operator follows its two operands: `2 1 + 3 *` means (2 + 1) × 3. Push numbers;
an operator pops two operands, combines them and pushes the result.

```python
--8<-- "dsa/u10_stacks.py:rpn"
```

Two details that cause wrong answers: the **first pop is the right operand** (it was pushed last), and problems that
say "truncate toward zero" need `int(a / b)`; Python's `a // b` rounds toward negative infinity, so `-7 // 2` is −4.

```pycon
>>> -7 // 2, int(-7 / 2)
(-4, -3)
```

## A stack that knows its minimum

Support `push`, `pop`, `top` and `get_min`, all in O(1). Store, with each value, the minimum of the stack at the
moment it was pushed. Popping restores the previous minimum automatically.

```python
--8<-- "dsa/u10_stacks.py:min-stack"
```

## Common mistakes

| Mistake | Effect |
| --- | --- |
| Calling `stack.pop()` or `stack[-1]` on an empty list | `IndexError`; check `if stack` first |
| Forgetting to check the stack is empty at the end | Accepts `"(("` |
| Using `//` where the problem says truncate toward zero | Wrong for negative results |
| Popping operands in the wrong order | Wrong for `-` and `/` |

## When to reach for it

- **Nesting**: brackets, tags, nested lists, decoding `3[ab]`-style strings.
- "**Most recent** unmatched / unfinished" item; **undo**; going **back** in a path (`..` in file paths).
- Turning recursion into a loop (lesson 17.1).
- "**Next greater / smaller**" questions: a special stack, lesson 10.3.

## Practice

--8<-- "practice-10.1.md"

## Quick check

??? question "Why can't a counter of open brackets replace the stack for three bracket types?"
    A counter knows how many brackets are open, not which kinds and in what order, so it accepts `([)]`.

??? question "In MinStack, why store the minimum with every item instead of in one variable?"
    After popping the current minimum, a single variable wouldn't know the previous minimum. Each stored pair
    remembers the minimum as it was at that height of the stack.

<div class="done-box" data-lesson="10.1"></div>
