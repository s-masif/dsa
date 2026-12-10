# 34.2 Geometry basics: points, lines and rectangles

*Extended · about 55 minutes · builds on [5.1](../core/hash-maps.md), [34.1](number-theory-randomness.md)*

Geometry problems in interviews are rarely about clever algorithms. They're about getting small calculations exactly right: do these points lie on one
line, do these rectangles overlap, is this a square? Most mistakes come from two sources: dividing (which brings in floating-point rounding and division
by zero) and edge cases (rectangles that only touch, vertical lines, repeated points). This lesson gives you a small toolkit that avoids both, using
integers only.

## Tool 1: the cross product

For three points O, A and B, the *cross product* of the vectors O→A and O→B is

> (A.x − O.x) × (B.y − O.y) − (A.y − O.y) × (B.x − O.x)

It's a single integer, and its sign tells you which way you turn going from O→A to O→B:

- **positive**: B is to the left of the line O→A (an anticlockwise turn),
- **negative**: B is to the right (a clockwise turn),
- **zero**: O, A and B are on one straight line.

```python
--8<-- "dsa/worked/l34_2.py:cross"
```

Its absolute value is also twice the area of the triangle OAB, which is why zero means "flat". The key benefit: comparing slopes with a cross product never
divides, so vertical lines (infinite slope) and rounding errors simply don't arise.

## Tool 2: overlap is two one-dimensional overlaps

Two intervals [a1, a2] and [b1, b2] on a line overlap in [max(a1, b1), min(a2, b2)], and that's non-empty when max(a1, b1) < min(a2, b2) (with ≤ if touching
counts). An axis-aligned rectangle is an x interval and a y interval, so two rectangles overlap exactly when their x intervals overlap *and* their y intervals
overlap, and the overlap is itself a rectangle whose width and height come from those two intervals. Lesson 13.2's interval rules, applied twice.

## Tool 3: squared distances

The distance between two points involves a square root, which is a floating-point number. If you only need to *compare* distances, compare squared distances
instead: (x1 − x2)² + (y1 − y2)². They're integers, and a < b exactly when a² < b² for non-negative a and b.

## Tool 4: a slope as a reduced fraction

To group points by the direction from a fixed point, store the direction (dx, dy) reduced by their greatest common divisor, with a fixed sign rule, so that
(4, 2), (2, 1) and (−2, −1) all become (2, 1). It's an exact key for a hash map, unlike the float `dy / dx`, and it handles vertical lines (dx = 0) without
special cases. Lesson 34.1 covers the gcd.

## The kinds of geometry problems

**Collinearity.** Are these points on one line? How many points lie on the best line? Cross products for checking, reduced slopes for grouping.

**Rectangle overlap and area.** Interval overlap on each axis. Rectangle Overlap and Rectangle Area below.

**Shape tests.** Is this a square or a rectangle? Compare squared side and diagonal lengths. Valid Square below.

**Counting shapes from points.** Fix part of the shape (one diagonal, or one side), and count the matching remaining points with a hash map. Detect Squares below.

## Spotting it in a problem

Coordinates, points, lines, rectangles or squares in the statement. Then reach for integers: cross products for direction, squared lengths for distance, gcd-reduced
pairs for slopes, and min/max for overlaps. If you find yourself writing `/` with coordinates, stop and look for the integer version.

## Worked problems

### LeetCode 1232 · Check If It Is a Straight Line (Easy)

Given at least two points, return true if they all lie on one straight line.

The first two points define the line (the problem promises distinct points). Every other point must make a zero cross product with them.

```python
--8<-- "dsa/worked/l34_2.py:lc1232"
```

O(n). Computing slopes with division would fail on a vertical line (division by zero) and risk rounding errors; the cross product avoids both. The tests compare
it with an exact slope check using Python's `Fraction`, on random points that lie on one line half of the time.

### LeetCode 836 · Rectangle Overlap (Easy)

Each rectangle is [x1, y1, x2, y2], with the bottom-left and top-right corners. Return true if they overlap with positive area; rectangles that only touch at
an edge or a corner don't count.

Tool 2, with strict comparisons because touching gives zero area.

```python
--8<-- "dsa/worked/l34_2.py:lc836"
```

O(1). The tests compare it with listing the unit cells each rectangle covers and checking whether the two sets share a cell, on small random rectangles.

### LeetCode 223 · Rectangle Area (Medium)

Given two axis-aligned rectangles, return the total area they cover together.

Add the two areas, then subtract the overlap, which was counted twice. The overlap's width and height come from Tool 2, and `max(0, ...)` turns "no overlap"
into zero instead of a negative number.

```python
--8<-- "dsa/worked/l34_2.py:lc223"
```

O(1). The tests compare it with counting the unit cells in the union of the two rectangles.

### LeetCode 593 · Valid Square (Medium)

Given four points in any order, return true if they form a square (with positive side length). The square doesn't have to line up with the axes.

The six pairwise squared distances of a square are four equal sides and two equal diagonals, each diagonal being twice a side (Pythagoras: d² = s² + s²).
Sort them and check exactly that. The order of the input points doesn't matter, and the `> 0` check rules out repeated points.

```python
--8<-- "dsa/worked/l34_2.py:lc593"
```

O(1). The tests compare it with trying all 24 orders of the points around the shape and checking for four equal sides and right angles with dot products, on
random squares (some tilted, some nudged slightly) and random point sets.

### LeetCode 2013 · Detect Squares (Medium)

Design a structure where `add(point)` adds a point (duplicates allowed, and each copy counts separately), and `count(point)` returns how many ways you can choose
three stored points that form an axis-aligned square of positive area together with the query point.

Fix the query point (x, y). Any square with it as a corner has another corner in the same column, (x, y2), and the side length is y2 − y. The other two corners
are then forced: (x ± side, y) and (x ± side, y2), with one choice for each side of the column. Multiply the counts of the three corners, since every combination
of copies is a different choice.

```python
--8<-- "dsa/worked/l34_2.py:lc2013"
```

`add` is O(1). `count` is O(number of distinct points in the query's column). The tests replay the statement's example and compare with trying every ordered triple of
stored points on random small inputs.

### LeetCode 149 · Max Points on a Line (Hard)

Given up to 300 distinct points, return the largest number of them that lie on one straight line.

For each point as an anchor, group the points after it by direction (Tool 4). Points with the same reduced direction lie on one line through the anchor. The best
line through this anchor has (largest group + 1) points. Every line with at least two points is found from its earliest point, so checking each anchor against the
points after it is enough.

```python
--8<-- "dsa/worked/l34_2.py:lc149"
```

O(n²) hash-map updates (plus a gcd each), about 45,000 for n = 300. The tests compare it with checking every pair of points with cross products against all other points,
on random sets.

## Mistakes people make

**Using floating-point slopes.** `dy / dx` fails on vertical lines and can make two slopes that should be equal differ in the last bit. Use cross products or
reduced integer pairs.

**Forgetting the sign rule for reduced directions.** Without it, (2, 1) and (−2, −1) are different keys for the same line.

**Getting edge rules backwards.** "Overlap" in 836 means positive area, so touching doesn't count; elsewhere, touching might count. Read which one the problem wants.

**Taking square roots.** Compare squared distances.

## Practice

--8<-- "practice-34.2.md"

## Check yourself

??? question "What does the sign of cross(O, A, B) tell you?"
    Positive: B is to the left of O→A (anticlockwise turn). Negative: to the right (clockwise). Zero: the three points are on one line.

??? question "Two rectangles have x intervals [0, 4] and [4, 6]. Do they overlap with positive area?"
    No. max(0, 4) = 4 is not less than min(4, 6) = 4, so the overlap on the x axis has zero width.

??? question "Why does Valid Square check the two largest squared distances equal 2 × the smallest?"
    In a square with side s, each diagonal has length s√2, so its square is 2s². Four equal sides alone could be a rhombus; the diagonal check rules that out.

## Follow-ups interviewers ask

??? question "How do you check whether two line segments cross?"
    Segment AB crosses CD when C and D are on opposite sides of AB and A and B are on opposite sides of CD: the cross products cross(A, B, C) and cross(A, B, D) have
    opposite signs, and the same for cross(C, D, A) and cross(C, D, B). Zero means touching or collinear, which needs a separate check of the ranges.

??? question "How would you find the area of a polygon given its corners in order?"
    The shoelace formula: half the absolute value of the sum of cross products of consecutive corners (taken around the polygon).

??? question "What about many rectangles and the total area they cover?"
    That's a sweep line over x with a segment tree over y (lesson 32.2's ideas), or, for small inputs, coordinate compression and a grid.

<div class="done-box" data-lesson="34.2"></div>
