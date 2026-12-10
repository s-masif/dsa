# 32.1 Range queries: Fenwick tree, segment tree, sparse table

*Extended · about 75 minutes · builds on [3.4](../foundations/binary-and-bits.md), [8.1](../core/prefix-sums.md), [17.1](../trees/binary-trees.md)*

Prefix sums (lesson 8.1) answer "what's the sum of positions 3 to 900?" in O(1), but only while the list stays the same. Change a single value
and every prefix sum after it is wrong, so rebuilding costs O(n). Many problems mix the two operations: update a value, ask about a range,
update another, ask again. For those you want a structure where both operations are fast, and there are three classic choices, each with its
own strengths.

The *Fenwick tree* is the shortest to write and handles sums with point updates. The *segment tree* is longer but handles any operation that
combines neatly, like minimum, maximum or greatest common divisor, and extends to updating whole ranges. The *sparse table* doesn't allow updates
at all, but answers range minimum questions in O(1). This lesson explains the idea behind each, and then uses them on problems where a plain list or
prefix sums would be too slow.

## Fenwick tree: prefix sums with updates

A Fenwick tree (also called a *binary indexed tree*) stores partial sums of blocks of the list, arranged so that any prefix is made of only a few
blocks and any position belongs to only a few blocks. The arrangement is chosen with binary. Position i (counting from 1 inside the tree) stores the
sum of a block that *ends* at i and whose length is i's lowest set bit, `i & −i`. Position 12, binary 1100, stores the sum of 4 positions, 9 to 12;
position 13, binary 1101, stores just itself.

To add up the first i positions, take the block at i, then jump back by its length to the block before it, and so on, dropping the lowest set bit each
time: at most log₂ n jumps. To update position i, add the change to the block at i and to every larger block that contains it, found by *adding* the
lowest set bit each time: again at most log₂ n steps.

```python
--8<-- "dsa/u30_extended.py:fenwick"
```

Both operations are **O(log n)**. A range sum is the difference of two prefix sums, which works for sums because subtraction undoes addition; that's why
a plain Fenwick tree can't answer range *minimum* questions. Typical uses are counting how many values smaller than x have been seen so far, counting
inversions, and keeping a frequency table that changes over time.

## Segment tree: any associative operation

A segment tree stores an answer for every node of a binary tree over the positions: the root covers the whole list, its two children cover the two halves,
and so on down to single positions at the leaves. Each node stores the combined answer for its range, such as the sum or the minimum. Any operation that's
*associative*, meaning it doesn't matter how you group it, works: sum, product, minimum, maximum, greatest common divisor, bitwise OR.

The version below stores the tree in a list of size 2n, with the leaves at positions n to 2n − 1 and the parent of node i at i // 2. An update changes a leaf
and recomputes its ancestors, O(log n). A query walks inwards from both ends of the range, taking whole nodes that lie inside it, and combines O(log n) of them.

```python
--8<-- "dsa/u30_extended.py:segment-tree"
```

Segment trees can also handle **range updates**, such as "add 5 to every position from 10 to 1,000", with a technique called *lazy propagation*: an update that
covers a node's whole range is stored at that node and only pushed down to its children when someone needs them. That version is longer, and it's worth studying
once this one feels comfortable.

## Sparse table: static ranges, O(1) minimum

If the list never changes, a different trick answers range minimum questions in O(1). Precompute the minimum of every block whose length is a power of two: all
blocks of length 1, 2, 4, 8, and so on, starting at every position. Any range is covered by two such blocks of the same length, one starting at its left end and
one ending at its right end. They may overlap, but overlapping doesn't matter for minimum or maximum, since counting a value twice doesn't change a minimum.

```python
--8<-- "dsa/u30_extended.py:sparse-table"
```

Building takes O(n log n) time and memory, and each query O(1). The overlap trick doesn't work for sums, because overlapping would count values twice.

## Choosing a structure

For sums on a list that never changes, use prefix sums: O(n) to build, O(1) per query. For minimum or maximum on a list that never changes, use a sparse table:
O(n log n) to build, O(1) per query. For sums with point updates, use a Fenwick tree: O(log n) for both. For minimum, maximum or any other associative operation
with updates, or for range updates, use a segment tree: O(log n) for both. All three structures are checked against direct computation over random lists with
random updates, and the Fenwick tree also against TheAlgorithms' implementation.

## The kinds of range-query problems

**Updates mixed with range questions.** The direct use: a list that changes, and sum or minimum questions in between. Range Sum Query – Mutable below.

**Counting what's been seen so far.** Walk through the data, and for each item ask "how many earlier items are smaller (or larger)?", using a Fenwick tree indexed by
value. If the values are large, first replace each by its rank in sorted order (*coordinate compression*). Count of Smaller Numbers After Self and Create Sorted Array
below.

**Static range minimum.** Many questions about the smallest value in a range, on data that doesn't change. Sparse table.

## Spotting it in a problem

Look for **updates** and **range questions** in the same problem, especially with 10⁵ of each, where rebuilding prefix sums would be O(n²). Look for "**how many
before me are smaller**" or "**larger**", inversion counts, and ranking as items arrive. If there are no updates, prefix sums or a sparse table are simpler.

## Worked problems

### LeetCode 307 · Range Sum Query – Mutable (Medium)

Design a `NumArray` that supports `update(index, val)`, which sets a value, and `sumRange(left, right)`, which returns the sum of a range. LeetCode makes up to
3 × 10⁴ calls in total.

Prefix sums would make every update O(n), and a plain list would make every query O(n); either can be too slow. A Fenwick tree makes both O(log n). The only detail
is that a Fenwick tree stores *changes*, not values: to set position i to a new value, add the difference between the new and the old value, which means keeping a copy
of the current values.

```python
--8<-- "dsa/worked/l32_1.py:lc307"
```

Building by n additions is O(n log n) (an O(n) build exists, but this is simpler); each call is then O(log n). A segment tree with sums instead of minimums works just as
well. The tests replay the problem's example and compare with a plain list on random sequences of updates and queries.

### LeetCode 315 · Count of Smaller Numbers After Self (Hard), the Fenwick way

Lesson 15.1 solved this with merge sort. Here's the other classic solution. Walk the list from the *right*. At each value x, the answer is "how many values already seen
(which are to the right of x) are smaller than x". Keep a Fenwick tree of counts indexed by value, and ask for the prefix sum up to x. Then add x to the tree. The values can be
negative or large, so first compress them to ranks 0 to k − 1, which keeps their order.

```python
--8<-- "dsa/worked/l32_1.py:lc315"
```

O(n log n) time, like the merge sort solution. It's shorter, and it generalises directly to "larger numbers before me" and similar questions. The tests compare it with checking
every pair.

### LeetCode 1649 · Create Sorted Array through Instructions (Hard)

You insert numbers one at a time into a sorted list. Each insertion costs the smaller of two counts: the numbers already in the list that are strictly smaller than the new one,
and those strictly larger. Return the total cost, modulo 10⁹ + 7.

Actually maintaining a sorted list would cost O(n) per insertion because of shifting. But we never need the list, only the two counts, and those are prefix sums over a frequency
table: the number of earlier values below x is the count of values 0 to x − 1, and the number above x is the total inserted so far minus the count of values 0 to x. A Fenwick tree
indexed by value gives both in O(log m) for values up to m.

```python
--8<-- "dsa/worked/l32_1.py:lc1649"
```

With up to 10⁵ instructions and values up to 10⁵, that's about 10⁵ × 17 steps, fast in any language. The modulus is applied at the end, because Python's integers can't overflow;
in Java or C++ you'd apply it as you go. The tests compare it with keeping an actual list and counting directly.

## Mistakes people make

Forgetting that a Fenwick tree stores changes, and adding the new value instead of the difference, makes sums drift. Mixing 0-based and 1-based positions is the most common Fenwick
bug; keep the conversion in one place, as `add` and `prefix_sum` do here. Using a sparse table on data that changes gives stale answers, and using its overlap trick for sums counts
values twice. And using value-indexed Fenwick trees without compressing large or negative values allocates a huge or invalid list.

## Practice

--8<-- "practice-32.1.md"

## Check yourself

??? question "Which positions does a Fenwick tree visit to compute the prefix sum of the first 13 positions?"
    13 (binary 1101), then 12 (1100), then 8 (1000): dropping the lowest set bit each time, three blocks.

??? question "Why can't a plain Fenwick tree answer range minimum questions?"
    A range answer comes from subtracting two prefix answers, and there's no way to 'subtract' a minimum.

??? question "Why does a sparse table answer range minimum in O(1) but not range sum?"
    It covers a range with two overlapping blocks. Overlap doesn't change a minimum but would count values twice in a sum.

## Follow-ups interviewers ask

??? question "Fenwick tree or segment tree?"
    For sums with point updates, a Fenwick tree is shorter. For minimum, maximum or range updates, a segment tree.

??? question "How do you build a Fenwick tree in O(n)?"
    Copy the values in, then for each i add tree[i] into tree[i + (i & −i)] once, going up. Each value is pushed to its parent block exactly once.

??? question "What if the values are up to 10⁹ in Count of Smaller Numbers After Self?"
    Compress them: replace each value by its rank among the sorted distinct values, so the Fenwick tree only needs as many positions as there are distinct
    values.
<div class="done-box" data-lesson="32.1"></div>
