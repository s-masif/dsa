# 16.1 Backtracking: subsets and combinations

*Core · about 40 minutes · builds on [14.2](recursion-trees.md), [1.1](../foundations/python-references.md)*

**You already know** recursion trees, and that saving a list that keeps changing requires a copy.

**After this lesson you'll be able to** generate every subset or combination with one template (choose, explore,
undo), prune branches that can't succeed, and state the cost.

## The problem

List every subset of `[1, 2, 3]`. There's no clever shortcut: the answer itself has 2³ = 8 subsets, and in general
2ⁿ. The task is to visit every possibility **exactly once** without writing n nested loops for an n you don't know in
advance.

## The idea: one decision per level

Think of each item as a yes/no **decision**. The decisions form a tree: level i decides item i. Every root-to-leaf path
is one subset. **Backtracking** walks this tree depth-first, keeping the current choices in one list, `path`:

1. **Choose:** add a choice to `path`.
2. **Explore:** recurse to make the remaining decisions.
3. **Undo:** remove the choice, restoring `path` for the next option.

<div class="stepper" data-trace="subsets"></div>

```python
--8<-- "dsa/u16_backtracking.py:subsets"
```

The `path.pop()` is the "back" in backtracking: after exploring everything below a choice, the path must look exactly
as it did before, so the next branch starts clean. And `path[:]` saves a snapshot: appending `path` itself would
store the same list 8 times, all empty at the end (lesson 1.1).

**Time and memory:** 2ⁿ leaves, and copying each subset costs up to n: **O(n · 2ⁿ) time.** Extra space besides the output is
the recursion depth, O(n). Since the output itself has that size, no method can do better.

## The loop form: choosing the next item

A second shape is often more convenient: at each level, **loop over which item comes next**, starting after the last
chosen one so every combination appears once, in increasing order. Every node of this tree is a valid partial answer.

```python
--8<-- "dsa/u16_backtracking.py:combinations"
```

### Pruning

`range(start, n - need + 2)` stops early when there aren't enough numbers left to fill the combination. Cutting a
branch that can't lead to an answer is **pruning**; it doesn't change the results, only the time.

## Reusing items: combination sum

Find all combinations of candidate numbers (each usable many times) that add up to a target. Two changes: recurse with
`i` instead of `i + 1` to allow reuse, and, after sorting, `break` as soon as a candidate is larger than what remains.

```python
--8<-- "dsa/u16_backtracking.py:combination-sum"
```

We checked every generator against `itertools` or a brute force.

## Common mistakes

| Mistake | Effect |
| --- | --- |
| `result.append(path)` | All saved answers are the same list |
| Forgetting `path.pop()` | Choices leak into other branches |
| Loop starting at 0 instead of `start` | Duplicates in a different order: [1, 2] and [2, 1] |
| Recursing with `i + 1` when reuse is allowed (or `i` when it's not) | Missing or extra answers |

## When to reach for it

- "**All** subsets / combinations / permutations / ways / placements", or "is there **any** arrangement…".
- Input sizes are small (n up to about 15–20), which signals exponential time is expected.

## Practice

--8<-- "practice-16.1.md"

## Quick check

??? question "Why must the subset generator call `path.pop()`?"
    After exploring the branch that includes `nums[i]`, the caller continues with other decisions that assume
    `nums[i]` isn't in the path. Popping restores the state the caller expects.

??? question "How many lists does `combinations(5, 2)` return?"
    C(5, 2) = 10.

<div class="done-box" data-lesson="16.1"></div>
