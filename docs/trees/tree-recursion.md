# 17.3 Tree recursion patterns

*Core · about 45 minutes · builds on [17.1](binary-trees.md)*

**You already know** how to visit every node of a tree recursively.

**After this lesson you'll be able to** solve most tree questions with one of three recursive shapes: **return a value
up**, **pass information down**, or **return one value and keep a separate best answer**.

## Shape 1: return a value up (postorder)

Ask: *if my children already knew their answer, could I compute mine?* Height is the classic case:

```python
--8<-- "dsa/u17_trees.py:height"
```

Size, sum, "is this tree symmetric", "are two trees the same", and "invert the tree" all follow this shape.

## Shape 2: pass information down (preorder)

Some questions depend on what's **above** a node: the sum of the path so far, the largest value seen, the bounds a
value must respect. Pass it as a parameter:

```python
--8<-- "dsa/u17_trees.py:path-sum"
```

Note the leaf test: a path must end at a **leaf**, so an empty child doesn't count as an end.

## Shape 3: return one thing, record another

**Diameter:** the longest path between any two nodes. At each node, the longest path that *bends* there uses the
deepest branch on the left plus the deepest on the right. But the parent can only extend a path through **one**
branch. So the function **returns** the depth (useful to the parent) and **records** the bending path in a separate
best value:

```python
--8<-- "dsa/u17_trees.py:diameter"
```

This "return for the parent, record for the answer" split also solves the maximum path sum and longest
same-value path problems. Mixing the two quantities up is the most common tree bug.

### Returning a flag inside the value

A balanced check needs the heights *and* a yes/no. Returning −1 for "unbalanced" combines them and stops extra work:

```python
--8<-- "dsa/u17_trees.py:balanced"
```

Checking `abs(height(left) − height(right))` separately at every node would recompute heights and cost O(n²) on a
chain-shaped tree; this version is O(n).

## Lowest common ancestor

The deepest node that has both p and q below it (or is one of them). Each call reports whether it found p or q in its
subtree; the first node where **both sides report something** is the answer.

```python
--8<-- "dsa/u17_trees.py:lca"
```

All functions in this lesson are tested on 800 random trees against simple brute-force checks.

## Choosing the shape

| The answer at a node depends on | Shape |
| --- | --- |
| answers from the children | Return up |
| what lies on the path from the root | Pass down |
| a best value over all nodes, built from child values | Return one, record another |

## Practice

--8<-- "practice-17.3.md"

## Quick check

??? question "In `diameter`, why does `depth` return `1 + max(left, right)` instead of `left + right`?"
    The parent can extend a path through only one of this node's branches; `left + right` is a path that turns here
    and can't be extended upwards.

<div class="done-box" data-lesson="17.3"></div>
