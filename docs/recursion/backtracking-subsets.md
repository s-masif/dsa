# 16.1 Backtracking: subsets and combinations

*Core · about 70 minutes · builds on [1.1](../foundations/python-references.md), [14.1](recursion.md), [14.2](recursion-trees.md)*

Some problems ask for *everything*:

- every subset of a list;
- every way to choose k numbers;
- every string of balanced brackets;
- every combination of coins that makes a total.

No clever formula skips the work, because the answer itself is large. What we need is a reliable way to visit every possibility exactly once. And we do not want a
group of nested loops whose depth we do not even know in advance.

That way is *backtracking*:

1. Build an answer one choice at a time.
2. Explore everything that can follow from those choices.
3. Then undo the last choice, and try the next one.

It is recursion (lesson 14.1) walking an exhaustive tree of choices (lesson 14.2). It fits a single template that you will use again for every problem in this lesson and the
next.

## The problem: list every subset

List every subset of `[1, 2, 3]`. There are 2³ = 8 of them, from the empty set to the whole list. In general, there are 2ⁿ.

For a fixed n, you could write n nested loops. But n is not fixed, and nested loops do not scale anyway.

## The idea: one decision per level

Think of each item as a yes-or-no decision: is it in the subset or not? The decisions form a tree:

- At the top, decide about item 1.
- On the next level, decide about item 2.
- Then item 3.

Every path from the top to the bottom is one combination of decisions, which is one subset.

Backtracking walks this tree depth-first. It keeps the current choices in a single list, `path`, and uses three moves:

1. ***Choose*:** add a choice to `path`.
2. ***Explore*:** recurse to make the remaining decisions.
3. ***Undo*:** remove the choice, so that `path` is back to how it was, ready for the next option.

<div class="stepper" data-trace="subsets"></div>

```python
--8<-- "dsa/u16_backtracking.py:subsets"
```

**Two lines in this code carry the whole technique.** Both are easy to get wrong.

- **`path.pop()` is the "back" in backtracking.** After exploring everything below a choice, `path` must look exactly as it did before. Then the next branch starts clean.
- **`path[:]` saves a *copy*.** Appending `path` itself would store the same list eight times. `path` ends up empty, so all eight saved answers would be empty. (Lesson 1.1
  explains why: they are all references to one list.)

**Cost.** The tree has 2ⁿ leaves, and copying each subset costs up to n. So the time is **O(n · 2ⁿ)**. Apart from the output, the memory is the recursion depth, O(n). The
output itself is that big, so no method can do fundamentally better.

## The second shape: choose what comes next

There is another way to draw the tree, and it is often more convenient. Do not decide yes or no about each item in turn. Instead, at each level, *loop over which item comes
next*. Only consider items after the last one chosen.

Starting after the last chosen item makes every combination appear exactly once, in increasing order: [1, 2] can be built, but [2, 1] cannot. In this tree, every node, not
only every leaf, is a valid partial answer.

```python
--8<-- "dsa/u16_backtracking.py:combinations"
```

### Pruning

Look at the upper limit of the loop in `combinations`: `range(start, n − need + 2)`. It stops early when not enough numbers are left to complete the combination. If we still
need three numbers and only two remain, there is no point in going further.

Cutting off a branch that cannot lead to an answer is called *pruning*.

- It never changes the results, only the time.
- On large search trees, it can change the time enormously.

The habit to build: before you recurse, ask "can this branch still succeed?".

## The kinds of choice trees

Most backtracking problems fit one of a few shapes. Recognising the shape tells you how to write the loop.

### Include or exclude

One level for each item, and two branches: take it or leave it. Subsets, and any problem where each item is either in or out, use this shape. It always has 2ⁿ leaves.

### Choose the next item (combinations)

One level for each *chosen* item, with a loop over candidates that starts after the last chosen one. This gives combinations without repeats or reorderings. It is the natural
shape when the answer has a fixed size k, or a target sum.

### Choose with reuse

Sometimes each candidate can be used any number of times, as in "combinations of coins that make a total". Then the recursion passes `i` instead of `i + 1`, so that the same
candidate can be chosen again.

Sorting the candidates first allows a strong pruning step. When a candidate is bigger than what is left to fill, every later candidate is too. So the loop can `break`.

```python
--8<-- "dsa/u16_backtracking.py:combination-sum"
```

### One slot per position, a few options each

Sometimes the answer has a fixed number of slots, and each slot has its own short list of options. An example is the letters on each digit of a phone keypad. The tree has one
level for each slot, and one branch for each option.

This is the *Cartesian product* of the option lists. Python's `itertools.product` calculates it directly. But writing it as backtracking is the step towards versions with rules.

### Building under a rule

The most interesting shape adds a rule about which choices are allowed at each moment. Then invalid answers are never even built.

Generating balanced brackets is the classic:

- you may open a bracket while fewer than n are open;
- you may close one only while it would match an open one.

Good rules prune most of the tree.

### Permutations and placements

Choosing an *ordering* instead of a set, or placing items on a board under constraints: these are the subject of lesson 16.2.

## Spotting it in a problem

**The words are "all"**: all subsets, all combinations, all ways, all valid strings, all placements. Or "**is there any** arrangement such that…".

**The limits are the other strong hint.** When n is at most 15 or 20, exponential time is expected, and backtracking is very probably the intended method.

If n is large, and the problem asks for a *count* instead of a list, the answer is usually dynamic programming instead (Part VI).

## Worked problems

### LeetCode 78 · Subsets, 77 · Combinations and 39 · Combination Sum (Medium)

These three are the lesson's code. Practise them together, because each one differs from the others in exactly one decision:

| Problem | Shape | What is recorded | Special rule |
| --- | --- | --- | --- |
| Subsets (78) | include or exclude | every leaf | |
| Combinations (77) | choose the next number from `start` | only paths of length k | the pruning limit |
| Combination Sum (39) | choose the next candidate from `i` (reuse allowed) | paths whose sum hits the target | `break` as soon as a candidate is more than the remainder |

If you can explain why each of those choices is what it is, you understand backtracking.

The tests compare all three with `itertools` or a brute force.

### LeetCode 17 · Letter Combinations of a Phone Number (Medium)

Given a string of digits from 2 to 9, return every letter string that they could stand for on a phone keypad. 2 is "abc", 3 is "def", and so on; 7 and 9 have four letters.
For `"23"`, the answer is the nine strings `"ad"`, `"ae"`, …, `"cf"`.

This is the "one slot per position" shape:

- one level for each digit;
- at that level, one branch for each letter on its key;
- when the path has one letter for each digit, it is a complete answer.

```python
--8<-- "dsa/worked/l16_1.py:lc17"
```

**Cost.** With up to four letters for each digit, and d digits, there are at most 4ᵈ answers, each of length d. So the time is O(d · 4ᵈ).

**The one trap is the empty input.** The problem wants an empty list, not a list that contains one empty string. Without the check at the top, the recursion would produce the
second.

The tests compare it with `itertools.product`.

### LeetCode 216 · Combination Sum III (Medium)

Find every combination of k different digits from 1 to 9 that add up to n. For k = 3 and n = 7, the only answer is `[1,2,4]`.

This is the "choose the next item" shape, with two stopping rules:

- the path stops growing when it has k digits;
- it is an answer only if the remaining sum is exactly 0.

Each digit can be used once, so the recursion continues from `d + 1`.

The digits are tried in increasing order. So as soon as a digit is bigger than the remaining sum, every later digit is too, and the loop can `break`. That single line removes
most of the tree.

```python
--8<-- "dsa/worked/l16_1.py:lc216"
```

**Cost.** There are at most C(9, k) combinations to consider, which is at most 126. So the cost is tiny, whatever the inputs.

The tests compare the function with filtering `itertools.combinations(range(1, 10), k)`.

### LeetCode 22 · Generate Parentheses (Medium)

Given n, return every string of n pairs of brackets that is correctly balanced. For n = 3, there are five: `"((()))"`, `"(()())"`, `"(())()"`, `"()(())"` and `"()()()"`.

**The brute force** builds all 2²ⁿ strings of brackets, and keeps the balanced ones.

**Backtracking with a rule** never builds an unbalanced string at all. Keep two counts: how many brackets have been opened, and how many have been closed.

- You may add `(` while fewer than n have been opened.
- You may add `)` only while fewer have been closed than opened, because a closing bracket must match an open one.

When the string reaches length 2n, it is balanced: n opened, n closed, and the second rule made sure that no prefix ever closed too many.

```python
--8<-- "dsa/worked/l16_1.py:lc22"
```

**Cost.** The number of answers is the n-th *Catalan number*, which grows roughly like 4ⁿ / n^1.5. The rules make sure that every leaf of the tree is an answer. So the work is
in proportion to the output.

Compare that with the brute force's 2²ⁿ = 4ⁿ strings, most of them invalid. The tests compare the function with exactly that brute force, for n up to 6.

## Mistakes people make

1. **`result.append(path)`** saves the same list again and again. Save `path[:]`.
2. **Forgetting `path.pop()`.** Choices leak into other branches.
3. **Starting the loop at 0 instead of `start`.** It produces the same combination in different orders, like [1, 2] and [2, 1].
4. **Recursing with `i + 1` when reuse is allowed, or with `i` when it is not.** It gives missing or extra answers.
5. **Forgetting the empty-input case.** It gives `[""]` where `[]` is expected.

## Practice

--8<-- "practice-16.1.md"

## Check yourself

??? question "Why must the subset generator call `path.pop()`?"
    After exploring the branch that includes `nums[i]`, the caller continues with decisions that assume that `nums[i]` is not in the path. Popping restores the state
    that the caller expects.

??? question "How many lists does `combinations(5, 2)` return?"
    C(5, 2) = 10.

??? question "In Generate Parentheses, why is every string of length 2n that the rules produce balanced?"
    It has exactly n opening brackets, so it has n closing ones too. And the closing rule means that no prefix ever has more closing than opening brackets.

## Follow-ups interviewers ask

??? question "Can you generate subsets without recursion?"
    Yes. Each number from 0 to 2ⁿ − 1 is a bitmask that says which items are in. Or build them by doubling a list: start with the empty subset, and add each item to
    copies of all the existing ones.

??? question "How do you avoid duplicate subsets when the input has repeated values?"
    Sort, and at each level, skip a value that equals the previous one at the same level. That is Subsets II.

??? question "What's the cost of listing all subsets?"
    There are 2ⁿ subsets, and copying each one costs up to n. So it is O(n · 2ⁿ). No method can be faster than the size of the output.
<div class="done-box" data-lesson="16.1"></div>
