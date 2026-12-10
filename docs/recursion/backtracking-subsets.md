# 16.1 Backtracking: subsets and combinations

*Core · about 70 minutes · builds on [1.1](../foundations/python-references.md), [14.1](recursion.md), [14.2](recursion-trees.md)*

Some problems ask for *everything*: every subset of a list, every way to pick k numbers, every string of balanced brackets,
every combination of coins that makes a total. There's no clever formula that skips the work, because the answer itself is
large. What's needed is a reliable way to visit every possibility exactly once, without writing a nest of loops whose depth
you don't even know in advance.

That way is *backtracking*. You build an answer one choice at a time, explore everything that can follow from those choices,
then undo the last choice and try the next one. It's recursion (lesson 14.1) walking an exhaustive tree of choices (lesson
14.2), and it fits a single template that you'll reuse for every problem in this lesson and the next.

## The problem: list every subset

List every subset of `[1, 2, 3]`. There are 2³ = 8 of them, from the empty set to the whole list, and in general 2ⁿ. For a
fixed n you could write n nested loops, but n isn't fixed, and nested loops don't scale anyway.

## The idea: one decision per level

Think of each item as a yes-or-no decision: is it in the subset or not? The decisions form a tree. At the top, decide about
item 1; on the next level, item 2; then item 3. Every path from the top to the bottom is one combination of decisions, which is
one subset. Backtracking walks this tree depth-first and keeps the current choices in a single list, `path`, using three moves.

*Choose*: add a choice to `path`. *Explore*: recurse to make the remaining decisions. *Undo*: remove the choice, so `path` is
back to how it was, ready for the next option.

<div class="stepper" data-trace="subsets"></div>

```python
--8<-- "dsa/u16_backtracking.py:subsets"
```

Two lines in this code carry the whole technique, and both are easy to get wrong. The `path.pop()` is the "back" in
backtracking: after exploring everything below a choice, `path` must look exactly as it did before, so that the next branch
starts clean. And `path[:]` saves a *copy*. Appending `path` itself would store the same list eight times, and since `path` ends
up empty, all eight saved answers would be empty (lesson 1.1 explains why: they're all references to one list).

The tree has 2ⁿ leaves, and copying each subset costs up to n, so the time is **O(n · 2ⁿ)**. Besides the output, the memory is
the recursion depth, O(n). Since the output itself is that big, no method can do fundamentally better.

## The second shape: choose what comes next

There's another way to draw the tree that is often more convenient. Instead of deciding yes or no about each item in turn, at each
level *loop over which item comes next*, only considering items after the last one chosen. Starting after the last chosen item
makes every combination appear exactly once, in increasing order, because [1, 2] can be built but [2, 1] can't. In this tree,
every node, not just every leaf, is a valid partial answer.

```python
--8<-- "dsa/u16_backtracking.py:combinations"
```

### Pruning

Look at the loop's upper limit in `combinations`: `range(start, n − need + 2)`. It stops early when there aren't enough numbers
left to complete the combination. If we still need three numbers and only two remain, there's no point going further. Cutting
off a branch that can't lead to an answer is called *pruning*. It never changes the results, only the time, and on large
search trees it can change the time enormously. The habit to build is: before recursing, ask "can this branch still succeed?".

## The kinds of choice trees

Most backtracking problems fit one of a few shapes. Recognising the shape tells you how to write the loop.

### Include or exclude

One level per item, two branches: take it or leave it. Subsets, and any problem where each item is either in or out, use this
shape. It always has 2ⁿ leaves.

### Choose the next item (combinations)

One level per *chosen* item, with a loop over candidates that starts after the last chosen one. This gives combinations without
repeats or reorderings, and it's the natural shape when the answer has a fixed size k or a target sum.

### Choose with reuse

When each candidate may be used any number of times, as in "combinations of coins that make a total", the recursion passes `i`
instead of `i + 1` so the same candidate can be chosen again. Sorting the candidates first allows a strong pruning step: once a
candidate is bigger than what's left to fill, every later candidate is too, so the loop can `break`.

```python
--8<-- "dsa/u16_backtracking.py:combination-sum"
```

### One slot per position, a few options each

Sometimes the answer has a fixed number of slots, and each slot has its own short list of options, like the letters on each
digit of a phone keypad. The tree has one level per slot and one branch per option. This is the *Cartesian product* of the
option lists, and Python's `itertools.product` computes it directly, but writing it as backtracking is the stepping stone to
versions with rules.

### Building under a rule

The most interesting shape adds a rule about which choices are allowed at each moment, so that invalid answers are never even
built. Generating balanced brackets is the classic: you may open a bracket while fewer than n are open, and close one only while
it would match an open one. Good rules prune most of the tree.

### Permutations and placements

Choosing an *ordering* rather than a set, or placing items on a board under constraints, are the subject of lesson 16.2.

## Spotting it in a problem

The words are "**all**": all subsets, all combinations, all ways, all valid strings, all placements; or "**is there any**
arrangement such that…". The constraints are the other strong hint. When n is at most 15 or 20, exponential time is expected,
and backtracking is very likely the intended approach. If n is large and the problem asks for a *count* rather than a list, the
answer is usually dynamic programming instead (Part VI).

## Worked problems

### LeetCode 78 · Subsets, 77 · Combinations and 39 · Combination Sum (Medium)

These three are the lesson's code, and they're best practised together because they differ in exactly one decision each. Subsets
(78) uses include-or-exclude and records every leaf. Combinations (77) chooses the next number from `start` and records only paths
of length k, with the pruning bound. Combination Sum (39) chooses the next candidate from `i` (reuse allowed), records paths whose
sum hits the target, and breaks as soon as a candidate exceeds the remainder. If you can explain why each of those three choices is
what it is, you understand backtracking. The tests compare all three with `itertools` or a brute force.

### LeetCode 17 · Letter Combinations of a Phone Number (Medium)

Given a string of digits from 2 to 9, return every letter string they could stand for on a phone keypad (2 is "abc", 3 is "def",
and so on, with 7 and 9 having four letters). For `"23"` the answer is the nine strings `"ad"`, `"ae"`, …, `"cf"`.

This is the "one slot per position" shape. There's one level for each digit, and at that level one branch for each letter on its
key. When the path has one letter per digit, it's a complete answer.

```python
--8<-- "dsa/worked/l16_1.py:lc17"
```

With up to four letters per digit and d digits, there are at most 4ᵈ answers, each of length d, so the time is O(d · 4ᵈ). The one
trap is the empty input: the problem wants an empty list, not a list containing one empty string, which is what the recursion
would produce without the check at the top. The tests compare it with `itertools.product`.

### LeetCode 216 · Combination Sum III (Medium)

Find every combination of k distinct digits from 1 to 9 that add up to n. For k = 3 and n = 7 the only answer is `[1,2,4]`.

This is the "choose the next item" shape with two stopping rules. The path stops growing when it has k digits, and it's an answer
only if the remaining sum is exactly 0. Because each digit can be used once, the recursion continues from `d + 1`. And because the
digits are tried in increasing order, as soon as a digit is bigger than the remaining sum, every later digit is too, so the loop can
`break`. That single line removes most of the tree.

```python
--8<-- "dsa/worked/l16_1.py:lc216"
```

There are at most C(9, k) combinations to consider, at most 126, so the cost is tiny whatever the inputs. The tests compare the
function with filtering `itertools.combinations(range(1, 10), k)`.

### LeetCode 22 · Generate Parentheses (Medium)

Given n, return every string of n pairs of brackets that is correctly balanced. For n = 3 there are five: `"((()))"`, `"(()())"`,
`"(())()"`, `"()(())"` and `"()()()"`.

The brute force builds all 2²ⁿ strings of brackets and keeps the balanced ones. Backtracking with a rule never builds an unbalanced
string at all. Keep two counts, how many brackets have been opened and how many closed. You may add `(` while fewer than n have been
opened. You may add `)` only while fewer have been closed than opened, because a closing bracket must match an open one. When the
string reaches length 2n, it's balanced: n opened, n closed, and the second rule made sure no prefix ever closed too many.

```python
--8<-- "dsa/worked/l16_1.py:lc22"
```

The number of answers is the n-th Catalan number, which grows roughly like 4ⁿ / n^1.5, and the rules make sure every leaf of the
tree is an answer, so the work is proportional to the output. Compare that with the brute force's 2²ⁿ = 4ⁿ strings, most of them
invalid. The tests compare the function with exactly that brute force for n up to 6.

## Mistakes people make

`result.append(path)` saves the same list over and over; save `path[:]`. Forgetting `path.pop()` lets choices leak into other
branches. Starting the loop at 0 instead of `start` produces the same combination in different orders, like [1, 2] and [2, 1].
Recursing with `i + 1` when reuse is allowed, or with `i` when it isn't, gives missing or extra answers. And forgetting the empty-input
case gives `[""]` where `[]` is expected.

## Practice

--8<-- "practice-16.1.md"

## Check yourself

??? question "Why must the subset generator call `path.pop()`?"
    After exploring the branch that includes `nums[i]`, the caller continues with decisions that assume `nums[i]` is not in
    the path. Popping restores the state the caller expects.

??? question "How many lists does `combinations(5, 2)` return?"
    C(5, 2) = 10.

??? question "In Generate Parentheses, why is every string of length 2n that the rules produce balanced?"
    It has exactly n opening brackets, so n closing ones too, and the closing rule means no prefix ever has more closing than
    opening brackets.

## Follow-ups interviewers ask

??? question "Can you generate subsets without recursion?"
    Yes: each number from 0 to 2ⁿ − 1 is a bitmask that says which items are in, or build them by doubling a list (start with the empty subset and add
    each item to copies of all existing ones).

??? question "How do you avoid duplicate subsets when the input has repeated values?"
    Sort, and at each level skip a value that equals the previous one at the same level. That's Subsets II.

??? question "What's the cost of listing all subsets?"
    There are 2ⁿ subsets and copying each one costs up to n, so O(n · 2ⁿ). No method can beat the size of the output.
<div class="done-box" data-lesson="16.1"></div>
