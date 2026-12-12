# 10.1 Stacks

*Core · about 55 minutes · builds on [1.2](../foundations/python-containers.md), [4.1](arrays.md)*

Think about how you read a sentence with a bracket in it (like this one, which has (a second bracket) inside it). When you reach a closing bracket,
you know immediately which opening bracket it closes: the most recent one that is still open.

In your head, you keep a pile of unfinished business. You add to the top when something opens, and you take from the top when something closes. That
pile is a *stack*. A surprising number of problems are about exactly that kind of bookkeeping: "the most recent unfinished thing first".

This lesson:

- introduces the stack, and shows that a Python list already is one;
- walks through the main kinds of stack problems: matching and nesting, evaluating expressions, going back along a path, and stacks that carry extra
  information.

The next two lessons build two more specialised tools on top of it: the queue and the monotonic stack.

## The idea: last in, first out

A stack is a pile where you only touch the top. There are three operations:

- *push*: put an item on the top;
- *pop*: take the top item off;
- *peek*: look at the top item without removing it.

The item that comes off is always the one that went on most recently and is still there. That is why a stack is called *last in, first out* (LIFO).

**A Python list is a perfectly good stack.**

| Stack operation | Python | Cost |
| --- | --- | --- |
| push x | `stack.append(x)` | O(1) |
| pop | `stack.pop()` | O(1) |
| peek | `stack[-1]` | O(1) |

All three are O(1), because they all work at the end of the list (lesson 4.1).

**One thing to remember:** popping or peeking at an empty list raises an `IndexError`. So whenever the stack might be empty, check `if stack` first.

## The first problem: matching brackets

Is a string of brackets like `{[()()]}` correctly nested?

**Counting is not enough.** `([)]` has one of each kind, opened and closed, but it is wrong. The `)` arrives while the most recent open bracket is a `[`. Each closing
bracket must match the most recent opening bracket that is still open. And "most recent, still open" is exactly what the top of a stack holds.

**The method.** Walk through the string:

1. Push each opening bracket.
2. For each closing bracket, the stack must not be empty, and its top must be the matching opener. Pop it.
3. At the end, the stack must be empty. Otherwise, some bracket was never closed.

<div class="stepper" data-trace="brackets"></div>

```python
--8<-- "dsa/u10_stacks.py:valid-brackets"
```

**Two separate ways to fail, which people forget:**

- a closing bracket arrives when the stack is already empty, as in `())`;
- opening brackets are left over at the end, as in `((`.

**Cost.** Each character is pushed and popped at most once, so the time is O(n). The stack can grow to O(n).

The tests compare this function with a brute force that keeps deleting `()`, `[]` and `{}` until nothing changes, on 3,000 random strings.

## The kinds of stack problems

### Matching and nesting

Brackets are the plainest example. The same structure appears whenever things open and close in a nested way: HTML tags, nested lists, function calls, and encoded
strings like `3[a2[c]]` (the worked problem Decode String below).

The stack holds whatever was "in progress" when the inner thing opened. So you can return to it when the inner thing closes.

### Evaluating expressions

Calculators and compilers use stacks to evaluate expressions. The simplest form is *reverse Polish notation* (RPN), where an operator comes after its two operands:
`2 1 + 3 *` means (2 + 1) × 3. There are no brackets, and no rules about which operator goes first.

The method:

- push each number;
- for an operator, pop two operands, combine them, and push the result.

```python
--8<-- "dsa/u10_stacks.py:rpn"
```

**Two details cause most wrong answers here:**

1. **The first pop is the *right* operand**, because it was pushed last. That is important for `−` and `/`.
2. **Truncation towards zero.** Many problems say that division "truncates toward zero". Python's `//` does not do that: it rounds towards negative infinity. So
   `-7 // 2` is −4, but truncation gives −3. `int(a / b)` truncates towards zero.

```pycon
>>> -7 // 2, int(-7 / 2)
(-4, -3)
```

Normal expressions with brackets and operator precedence (`2 + 3 * (4 − 1)`) can be handled with two stacks, one for numbers and one for operators. But that is more than
most interviews ask. The RPN version is the one to know well.

### Going back along a path

Whenever you move forward through something, and sometimes need to undo the last step, a stack records the path. Examples:

- the back button of a browser;
- the undo list of an editor;
- `..` in a file path.

The worked problem Simplify Path below is the standard interview version.

### A stack that carries extra information

Sometimes you need to know something about the whole stack at every moment, such as its smallest item.

**The trick:** store that information *with each item, when it is pushed*. Alongside each value, store the minimum of the stack at the moment it went on. Then popping
automatically restores the previous minimum, with no searching. That is the worked problem Min Stack below.

### Simulating recursion, and the monotonic stack

Two more uses get their own lessons:

- **Recursion.** Every recursive function runs on a stack, the *call stack*. Any recursion can be rewritten as a loop with an explicit stack. That is how deep tree
  searches avoid Python's recursion limit (lessons 14.1 and 17.1).
- **The monotonic stack.** A stack that is kept in sorted order answers "what is the next larger item?" for every position, in one pass. That is lesson 10.3.

## Spotting it in a problem

These signs point to a stack:

- **nesting**: brackets, tags, nested structures, encodings with counts and brackets (the strongest sign);
- "the **most recent** unmatched or unfinished item", **undo**, **going back** a step;
- expressions in reverse Polish notation, which are pure stack problems;
- wanting to look at "the previous item that is still relevant", which may not be the item just before.

## Worked problems

### LeetCode 155 · Min Stack (Medium)

Design a stack that supports `push`, `pop`, `top` and `getMin`, all in O(1) time. `getMin` returns the smallest item that is currently on the stack.

**Why one variable is not enough.** Seeing why is the whole problem:

1. Push 5, then 2, then 7. The minimum is 2.
2. Pop 7 and pop 2. The minimum should be 5 again.
3. But a variable `current_min` still says 2. Finding 5 would mean searching the stack, which is O(n).

**The fix:** remember the minimum *as it was at each height of the stack*. Each entry on the stack is a pair: the value, and the minimum of everything at or below it.

- **Push** calculates the new pair's minimum from the value and the minimum of the entry below.
- **Pop** removes a pair. The entry that is now on top already knows the minimum of what is left.

| operation | stack after it (value, minimum) | getMin |
| --- | --- | --- |
| push 5 | (5, 5) | 5 |
| push 2 | (5, 5), (2, 2) | 2 |
| push 7 | (5, 5), (2, 2), (7, 2) | 2 |
| pop | (5, 5), (2, 2) | 2 |
| pop | (5, 5) | 5 |

```python
--8<-- "dsa/u10_stacks.py:min-stack"
```

**Cost.** Every operation is O(1). The memory is O(n): two numbers for each item. (Our method is called `get_min`, in Python style. LeetCode's template calls it `getMin`.)

**A common variation** keeps a second stack that holds only the minimums. It pushes onto that stack only when a new value is less than or equal to the current minimum. It
saves memory when the minimum rarely changes. But the pair version is easier to get right.

The tests run the example from the problem. Then they compare the class with one that simply calls `min` over a list, on random series of operations.

### LeetCode 71 · Simplify Path (Medium)

You get an absolute Unix-style file path. Return its simplest form. The rules:

- `.` means "this folder", and you can drop it.
- `..` means "go up one folder". At the root, it does nothing.
- Several slashes in a row count as one.
- Any other name, including `...`, is a normal folder name.
- The result starts with one slash, has single slashes between folder names, and has no slash at the end.

For `"/home//foo/"`, the answer is `"/home/foo"`. For `"/a/./b/../../c/"`, it is `"/c"`.

**The method.**

1. Split on `/`. That changes the path into a list of parts. Repeated slashes and a slash at the end give empty parts. Skip them, and skip `.` too.
2. What is left is a series of "go into folder X" and "go up". The folders that we are currently inside form a stack:
   - going into a folder pushes it;
   - going up pops the last one.
3. At the end, the stack, read from bottom to top, is the simplified path.

```python
--8<-- "dsa/worked/l10_1.py:lc71"
```

**Cost.** Each part is pushed and popped at most once. So the time is O(n) for a path of length n, with O(n) memory.

**Cases worth testing by hand:**

- `"/../"`: going up at the root stays at the root, so the answer is `"/"`;
- `"/..."`: three dots is a name, not a command.

The tests compare the function with Python's own `posixpath.normpath`, which follows the same rules for these inputs.

### LeetCode 394 · Decode String (Medium)

An encoded string uses `k[text]` to mean "text repeated k times". These can be nested. Decode it. `"3[a]2[bc]"` becomes `"aaabcbc"`, and `"3[a2[c]]"` becomes `"accaccacc"`.
The counts can have more than one digit.

**This is a nesting problem, so ask: what must you remember when a bracket opens?** Take `3[a2[c]]`, and stop at the second `[` (after the `a`):

- You are in the middle of building `"a"` for the outer bracket.
- You are about to start a new inner piece that will be repeated 2 times.

So you push the pair ("the text built so far", "how many times the new piece repeats"), and start an empty piece.

When the matching `]` arrives, you pop that pair and combine: the text built before, followed by the finished piece repeated. Then you continue building the outer text.

```python
--8<-- "dsa/worked/l10_1.py:lc394"
```

**Multi-digit counts.** The line `number = number * 10 + int(ch)` builds a count one digit at a time. So `"12[a]"` gives 12 copies, not 1 and then 2.

**Cost.** The time is proportional to the length of the *output*, because that is how many characters are built. The stack holds one pair for each open bracket.

A recursive solution is equally good. It calls itself at each `[` and returns at each `]`, so it uses the call stack instead of an explicit stack.

The tests compare this function with a brute force that repeatedly expands the innermost `k[text]` with a regular expression.

## Mistakes people make

1. **Popping or peeking at an empty stack.** It raises an error. Check first.
2. **Forgetting to check that the stack is empty at the end.** That accepts strings like `"(("`.
3. **Popping the operands in the wrong order** in expression problems. That breaks subtraction and division.
4. **Using `//` when the problem says "truncate toward zero".** That breaks negative results.
5. **In Min Stack, keeping one variable for the minimum.** It loses the previous minimum after a pop.

## Practice

--8<-- "practice-10.1.md"

## Check yourself

??? question "Why can't a counter of open brackets replace the stack for three bracket types?"
    A counter knows how many brackets are open, but not which kinds and in what order. So it accepts `([)]`.

??? question "In Min Stack, why store the minimum with every item instead of in one variable?"
    After you pop the current minimum, a single variable would not know the previous one. Each stored pair remembers the minimum as it was at that height of the stack.

??? question "In Decode String, what exactly is pushed when a `[` is reached, and why?"
    The text built so far for the outer piece, and the repeat count for the new inner piece. Both are needed again when the matching `]` arrives.

## Follow-ups interviewers ask

??? question "Can Valid Parentheses be done without a stack?"
    With only one kind of bracket, a counter is enough. With several kinds, you need to know which kind was opened most recently, and that is exactly what a stack
    stores.

??? question "How would you design Min Stack with less memory?"
    Push to the minimum stack only when the new value is less than or equal to the current minimum. Pop from it only when the popped value equals it. Equal values must
    be pushed, so that duplicates are handled.

??? question "How would you evaluate an expression with + and * and brackets, written normally?"
    Change it into postfix (RPN) with a stack of operators (the *shunting-yard* method), and then evaluate the postfix. Or evaluate it directly with two stacks, one for
    numbers and one for operators.
<div class="done-box" data-lesson="10.1"></div>
