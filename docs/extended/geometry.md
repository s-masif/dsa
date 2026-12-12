# 34.2 Geometry basics: points, lines and rectangles

*Extended · about 55 minutes · builds on [5.1](../core/hash-maps.md), [34.1](number-theory-randomness.md)*

Geometry problems in interviews are rarely about clever algorithms. They are about getting small calculations exactly right:

- Do these points lie on one line?
- Do these rectangles overlap?
- Is this a square?

Most mistakes come from two sources:

- **dividing,** which brings in floating-point rounding and division by zero;
- **edge cases:** rectangles that only touch, vertical lines, repeated points.

This lesson gives you a small toolkit that avoids both, using integers only.

## Tool 1: the cross product

For three points O, A and B, the *cross product* of the vectors O→A and O→B is

> (A.x − O.x) × (B.y − O.y) − (A.y − O.y) × (B.x − O.x)

It is a single integer. Its sign tells you which way you turn going from O→A to O→B:

- **positive:** B is to the left of the line O→A (an anticlockwise turn);
- **negative:** B is to the right (a clockwise turn);
- **zero:** O, A and B are on one straight line.

```python
--8<-- "dsa/worked/l34_2.py:cross"
```

**Its absolute value is also twice the area of the triangle OAB.** That is why zero means "flat".

**The key benefit:** comparing slopes with a cross product never divides. So vertical lines (infinite slope) and rounding errors simply do not occur.

## Tool 2: overlap is two one-dimensional overlaps

Two intervals [a1, a2] and [b1, b2] on a line overlap in [max(a1, b1), min(a2, b2)]. That is non-empty when max(a1, b1) < min(a2, b2) (with ≤ if touching counts).

An axis-aligned rectangle is an x interval and a y interval. So:

- two rectangles overlap exactly when their x intervals overlap *and* their y intervals overlap;
- the overlap is itself a rectangle, whose width and height come from those two intervals.

These are the interval rules of lesson 13.2, applied twice.

## Tool 3: squared distances

The distance between two points involves a square root, which is a floating-point number. If you only need to *compare* distances, compare squared distances instead: (x1 − x2)² + (y1 − y2)².

- They are integers.
- a < b exactly when a² < b², for non-negative a and b.

## Tool 4: a slope as a reduced fraction

To group points by the direction from a fixed point, store the direction (dx, dy):

- reduced by their greatest common divisor;
- with a fixed sign rule.

Then (4, 2), (2, 1) and (−2, −1) all become (2, 1). It is an exact key for a hash map, unlike the float `dy / dx`. And it handles vertical lines (dx = 0) without special cases. Lesson 34.1 covers the
gcd.

## The kinds of geometry problems

| Kind | Examples | Tool |
| --- | --- | --- |
| **Collinearity** | are these points on one line? How many points lie on the best line? | cross products for checking; reduced slopes for grouping |
| **Rectangle overlap and area** | Rectangle Overlap and Rectangle Area, below | interval overlap on each axis |
| **Shape tests** | is this a square or a rectangle? Valid Square, below | compare squared side and diagonal lengths |
| **Counting shapes from points** | Detect Squares, below | fix part of the shape (one diagonal, or one side), and count the matching remaining points with a hash map |

## Spotting it in a problem

The statement has coordinates, points, lines, rectangles or squares. Then use integers:

- cross products for direction;
- squared lengths for distance;
- gcd-reduced pairs for slopes;
- min/max for overlaps.

If you find yourself writing `/` with coordinates, stop, and look for the integer version.

## Worked problems

### LeetCode 1232 · Check If It Is a Straight Line (Easy)

Given at least two points, return true if they all lie on one straight line.

The first two points define the line (the problem promises different points). Every other point must make a zero cross product with them.

```python
--8<-- "dsa/worked/l34_2.py:lc1232"
```

**Cost.** O(n).

**Why not slopes?** Calculating slopes with division would fail on a vertical line (division by zero), and risk rounding errors. The cross product avoids both.

The tests compare it with an exact slope check using Python's `Fraction`, on random points that lie on one line half of the time.

### LeetCode 836 · Rectangle Overlap (Easy)

Each rectangle is [x1, y1, x2, y2], with the bottom-left and top-right corners. Return true if they overlap with positive area. Rectangles that only touch at an edge or a corner do not count.

This is Tool 2, with strict comparisons, because touching gives zero area.

```python
--8<-- "dsa/worked/l34_2.py:lc836"
```

**Cost.** O(1).

The tests compare it with listing the unit cells that each rectangle covers, and checking whether the two sets share a cell, on small random rectangles.

### LeetCode 223 · Rectangle Area (Medium)

Given two axis-aligned rectangles, return the total area that they cover together.

1. Add the two areas.
2. Subtract the overlap, which was counted twice.

The overlap's width and height come from Tool 2. `max(0, ...)` changes "no overlap" into zero, instead of a negative number.

```python
--8<-- "dsa/worked/l34_2.py:lc223"
```

**Cost.** O(1).

The tests compare it with counting the unit cells in the union of the two rectangles.

### LeetCode 593 · Valid Square (Medium)

Given four points in any order, return true if they form a square (with positive side length). The square does not have to line up with the axes.

**The six pairwise squared distances of a square** are four equal sides and two equal diagonals. Each diagonal is twice a side (Pythagoras: d² = s² + s²).

Sort them, and check exactly that.

- The order of the input points does not matter.
- The `> 0` check rules out repeated points.

```python
--8<-- "dsa/worked/l34_2.py:lc593"
```

**Cost.** O(1).

The tests compare it with trying all 24 orders of the points around the shape, and checking for four equal sides and right angles with dot products. They use random squares (some tilted, some moved
slightly) and random point sets.

### LeetCode 2013 · Detect Squares (Medium)

Design a structure with two operations:

- `add(point)` adds a point. Duplicates are allowed, and each copy counts separately.
- `count(point)` returns how many ways you can choose three stored points that form an axis-aligned square of positive area together with the query point.

**Fix the query point (x, y).**

1. Any square with it as a corner has another corner in the same column, (x, y2). The side length is y2 − y.
2. The other two corners are then forced: (x ± side, y) and (x ± side, y2), with one choice for each side of the column.
3. Multiply the counts of the three corners, because every combination of copies is a different choice.

```python
--8<-- "dsa/worked/l34_2.py:lc2013"
```

**Cost.** `add` is O(1). `count` is O(number of distinct points in the query's column).

The tests replay the statement's example, and compare with trying every ordered triple of stored points, on random small inputs.

### LeetCode 149 · Max Points on a Line (Hard)

Given up to 300 different points, return the largest number of them that lie on one straight line.

1. For each point as an anchor, group the points after it by direction (Tool 4).
2. Points with the same reduced direction lie on one line through the anchor.
3. The best line through this anchor has (largest group + 1) points.

**Why checking each anchor against the points after it is enough:** every line with at least two points is found from its earliest point.

```python
--8<-- "dsa/worked/l34_2.py:lc149"
```

**Cost.** O(n²) hash-map updates (plus a gcd each): about 45,000 for n = 300.

The tests compare it with checking every pair of points with cross products against all other points, on random sets.

## Mistakes people make

1. **Using floating-point slopes.** `dy / dx` fails on vertical lines, and can make two slopes that should be equal differ in the last bit. Use cross products, or reduced integer pairs.
2. **Forgetting the sign rule for reduced directions.** Without it, (2, 1) and (−2, −1) are different keys for the same line.
3. **Getting edge rules backwards.** "Overlap" in 836 means positive area, so touching does not count. Elsewhere, touching might count. Read which one the problem wants.
4. **Taking square roots.** Compare squared distances.

## Practice

--8<-- "practice-34.2.md"

## Check yourself

??? question "What does the sign of cross(O, A, B) tell you?"
    Positive: B is to the left of O→A (anticlockwise turn). Negative: to the right (clockwise). Zero: the three points are on one line.

??? question "Two rectangles have x intervals [0, 4] and [4, 6]. Do they overlap with positive area?"
    No. max(0, 4) = 4 is not less than min(4, 6) = 4. So the overlap on the x axis has zero width.

??? question "Why does Valid Square check the two largest squared distances equal 2 × the smallest?"
    In a square with side s, each diagonal has length s√2, so its square is 2s². Four equal sides alone could be a rhombus. The diagonal check rules that out.

## Follow-ups interviewers ask

??? question "How do you check whether two line segments cross?"
    Segment AB crosses CD when C and D are on opposite sides of AB, and A and B are on opposite sides of CD. That means that the cross products cross(A, B, C) and cross(A, B, D)
    have opposite signs, and the same for cross(C, D, A) and cross(C, D, B). Zero means touching or collinear, which needs a separate check of the ranges.

??? question "How would you find the area of a polygon given its corners in order?"
    The shoelace formula: half the absolute value of the sum of cross products of consecutive corners (taken around the polygon).

??? question "What about many rectangles and the total area they cover?"
    That is a sweep line over x, with a segment tree over y (the ideas of lesson 32.2). For small inputs, use coordinate compression and a grid.

<div class="done-box" data-lesson="34.2"></div>
