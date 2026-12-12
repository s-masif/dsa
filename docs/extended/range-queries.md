# 32.1 Range queries: Fenwick tree, segment tree, sparse table

*Extended · about 75 minutes · builds on [3.4](../foundations/binary-and-bits.md), [8.1](../core/prefix-sums.md), [17.1](../trees/binary-trees.md)*

Prefix sums (lesson 8.1) answer "what is the sum of positions 3 to 900?" in O(1), but only while the list stays the same. Change a single value, and every prefix sum after it is wrong.
So rebuilding costs O(n).

Many problems mix the two operations: update a value, ask about a range, update another, ask again. For those, you want a structure where both operations are fast. There are three
classic choices, each with its own strengths:

| Structure | Strength |
| --- | --- |
| *Fenwick tree* | the shortest to write; handles sums with point updates |
| *segment tree* | longer, but handles any operation that combines neatly, like minimum, maximum or greatest common divisor; extends to updating whole ranges |
| *sparse table* | does not allow updates at all, but answers range minimum questions in O(1) |

This lesson explains the idea behind each. Then it uses them on problems where a plain list or prefix sums would be too slow.

## Fenwick tree: prefix sums with updates

A Fenwick tree (also called a *binary indexed tree*) stores partial sums of blocks of the list. The blocks are arranged so that:

- any prefix is made of only a few blocks;
- any position belongs to only a few blocks.

**The arrangement is chosen with binary.** Position i (counting from 1 inside the tree) stores the sum of a block that *ends* at i, and whose length is i's lowest set bit, `i & −i`.

- Position 12, binary 1100, stores the sum of 4 positions: 9 to 12.
- Position 13, binary 1101, stores just itself.

**To add up the first i positions:** take the block at i, then jump back by its length to the block before it, and so on. Each jump drops the lowest set bit. That is at most log₂ n jumps.

**To update position i:** add the change to the block at i, and to every larger block that contains it. Those are found by *adding* the lowest set bit each time. Again, that is at most log₂ n
steps.

```python
--8<-- "dsa/u30_extended.py:fenwick"
```

**Cost.** Both operations are **O(log n)**.

**A range sum is the difference of two prefix sums.** That works for sums, because subtraction undoes addition. It is why a plain Fenwick tree cannot answer range *minimum* questions.

**Typical uses:** counting how many values smaller than x have been seen so far; counting inversions; keeping a frequency table that changes over time.

## Segment tree: any associative operation

A segment tree stores an answer for every node of a binary tree over the positions:

- the root covers the whole list;
- its two children cover the two halves;
- and so on, down to single positions at the leaves.

Each node stores the combined answer for its range, such as the sum or the minimum. Any operation that is *associative*, meaning that it does not matter how you group it, works: sum, product,
minimum, maximum, greatest common divisor, bitwise OR.

**The version below stores the tree in a list of size 2n.** The leaves are at positions n to 2n − 1, and the parent of node i is at i // 2.

- **An update** changes a leaf and calculates its ancestors again: O(log n).
- **A query** walks inwards from both ends of the range, takes whole nodes that are inside it, and combines O(log n) of them.

```python
--8<-- "dsa/u30_extended.py:segment-tree"
```

**Segment trees can also handle range updates,** such as "add 5 to every position from 10 to 1,000". The method is called *lazy propagation*: an update that covers a node's whole range is stored
at that node, and only pushed down to its children when someone needs them. That version is longer. It is worth studying when this one feels comfortable (lesson 32.2).

## Sparse table: static ranges, O(1) minimum

If the list never changes, a different method answers range minimum questions in O(1):

1. Calculate in advance the minimum of every block whose length is a power of two: all blocks of length 1, 2, 4, 8, and so on, starting at every position.
2. Any range is covered by two such blocks of the same length: one that starts at its left end, and one that ends at its right end.
3. They may overlap. But overlapping does not matter for minimum or maximum, because counting a value twice does not change a minimum.

```python
--8<-- "dsa/u30_extended.py:sparse-table"
```

**Cost.** Building takes O(n log n) time and memory, and each query O(1).

**The overlap method does not work for sums,** because overlapping would count values twice.

## Choosing a structure

| Operation | Updates? | Structure | Build | Query / update |
| --- | --- | --- | --- | --- |
| sums | no | prefix sums | O(n) | O(1) for each query |
| minimum or maximum | no | sparse table | O(n log n) | O(1) for each query |
| sums | point updates | Fenwick tree | | O(log n) for both |
| minimum, maximum or any other associative operation; or range updates | yes | segment tree | | O(log n) for both |

All three structures are checked against direct calculation over random lists with random updates. The Fenwick tree is also checked against TheAlgorithms' implementation.

## The kinds of range-query problems

**Updates mixed with range questions.** The direct use: a list that changes, and sum or minimum questions in between. Range Sum Query – Mutable, below.

**Counting what has been seen so far.** Walk through the data. For each item, ask "how many earlier items are smaller (or larger)?", using a Fenwick tree indexed by value. If the values are large,
first replace each one by its rank in sorted order (*coordinate compression*). Count of Smaller Numbers After Self and Create Sorted Array, below.

**Static range minimum.** Many questions about the smallest value in a range, on data that does not change. Sparse table.

## Spotting it in a problem

**Look for:**

- **updates** and **range questions** in the same problem, especially with 10⁵ of each, where rebuilding prefix sums would be O(n²);
- "**how many before me are smaller**" or "**larger**", inversion counts, and ranking as items arrive.

If there are no updates, prefix sums or a sparse table are simpler.

## Worked problems

### LeetCode 307 · Range Sum Query – Mutable (Medium)

Design a `NumArray` that supports two operations:

- `update(index, val)`, which sets a value;
- `sumRange(left, right)`, which returns the sum of a range.

LeetCode makes up to 3 × 10⁴ calls in total.

Prefix sums would make every update O(n). A plain list would make every query O(n). Either can be too slow. A Fenwick tree makes both O(log n).

**The only detail:** a Fenwick tree stores *changes*, not values. To set position i to a new value, add the difference between the new and the old value. That means keeping a copy of the current
values.

```python
--8<-- "dsa/worked/l32_1.py:lc307"
```

**Cost.** Building by n additions is O(n log n). (An O(n) build exists, but this is simpler.) Each call is then O(log n).

A segment tree with sums instead of minimums works just as well.

The tests replay the problem's example, and compare with a plain list on random sequences of updates and queries.

### LeetCode 315 · Count of Smaller Numbers After Self (Hard), the Fenwick way

Lesson 15.1 solved this with merge sort. Here is the other classic solution:

1. Walk the list from the *right*.
2. At each value x, the answer is "how many values already seen (which are to the right of x) are smaller than x".
3. Keep a Fenwick tree of counts, indexed by value, and ask for the prefix sum up to x.
4. Then add x to the tree.

**The values can be negative or large.** So first compress them to ranks 0 to k − 1. That keeps their order.

```python
--8<-- "dsa/worked/l32_1.py:lc315"
```

**Cost.** O(n log n) time, like the merge sort solution.

It is shorter, and it extends directly to "larger numbers before me" and similar questions.

The tests compare it with checking every pair.

### LeetCode 1649 · Create Sorted Array through Instructions (Hard)

You insert numbers one at a time into a sorted list. Each insertion costs the smaller of two counts:

- the numbers already in the list that are strictly smaller than the new one;
- those that are strictly larger.

Return the total cost, modulo 10⁹ + 7.

**Actually keeping a sorted list** would cost O(n) for each insertion, because of shifting.

**But we never need the list, only the two counts.** Those are prefix sums over a frequency table:

- the number of earlier values below x is the count of values 0 to x − 1;
- the number above x is the total inserted so far, minus the count of values 0 to x.

A Fenwick tree indexed by value gives both in O(log m), for values up to m.

```python
--8<-- "dsa/worked/l32_1.py:lc1649"
```

**Cost.** With up to 10⁵ instructions and values up to 10⁵, that is about 10⁵ × 17 steps. That is fast in any language.

**The modulus is applied at the end,** because Python's integers cannot overflow. In Java or C++, you would apply it as you go.

The tests compare it with keeping an actual list and counting directly.

## Mistakes people make

1. **Forgetting that a Fenwick tree stores changes,** and adding the new value instead of the difference. The sums drift.
2. **Mixing 0-based and 1-based positions.** This is the most common Fenwick bug. Keep the conversion in one place, as `add` and `prefix_sum` do here.
3. **Using a sparse table on data that changes.** It gives old, wrong answers. **Using its overlap method for sums** counts values twice.
4. **Using value-indexed Fenwick trees without compressing large or negative values.** It makes a huge or invalid list.

## Practice

--8<-- "practice-32.1.md"

## Check yourself

??? question "Which positions does a Fenwick tree visit to compute the prefix sum of the first 13 positions?"
    13 (binary 1101), then 12 (1100), then 8 (1000). It drops the lowest set bit each time: three blocks.

??? question "Why can't a plain Fenwick tree answer range minimum questions?"
    A range answer comes from subtracting two prefix answers. There is no way to 'subtract' a minimum.

??? question "Why does a sparse table answer range minimum in O(1) but not range sum?"
    It covers a range with two overlapping blocks. Overlap does not change a minimum, but it would count values twice in a sum.

## Follow-ups interviewers ask

??? question "Fenwick tree or segment tree?"
    For sums with point updates, a Fenwick tree is shorter. For minimum, maximum or range updates, a segment tree.

??? question "How do you build a Fenwick tree in O(n)?"
    Copy the values in. Then, for each i, add tree[i] into tree[i + (i & −i)] once, going up. Each value is pushed to its parent block exactly once.

??? question "What if the values are up to 10⁹ in Count of Smaller Numbers After Self?"
    Compress them: replace each value by its rank among the sorted distinct values. Then the Fenwick tree only needs as many positions as there are distinct values.
<div class="done-box" data-lesson="32.1"></div>
