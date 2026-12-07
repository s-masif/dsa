# 32.1 Range queries: Fenwick tree, segment tree, sparse table

*Extended · about 50 minutes · builds on [8.1](../core/prefix-sums.md), [17.1](../trees/binary-trees.md), [3.4](../foundations/binary-and-bits.md)*

**You already know** prefix sums, which answer range sums in O(1) but must be rebuilt in O(n) after any change.

**After this lesson you'll be able to** answer range queries while values change, in O(log n) per operation, and pick
between the three classic structures.

## Fenwick tree (binary indexed tree): prefix sums with updates

Each slot `tree[i]` stores the sum of a block of positions ending at i, whose length is i's lowest set bit (`i & -i`).
A prefix sum adds O(log n) blocks; an update touches O(log n) blocks.

```python
--8<-- "dsa/u30_extended.py:fenwick"
```

Short to write and fast; it handles sums (anything with an inverse, for range = prefix − prefix). Typical uses:
counting smaller elements to the right, inversions, dynamic frequency tables.

## Segment tree: any associative operation

A segment tree stores the answer (sum, min, max, gcd) for each node's range; the root covers everything, leaves are
single positions. Stored in an array of size 2n, the parent of node i is i // 2. Updates change a leaf and recompute its
ancestors; queries combine O(log n) nodes:

```python
--8<-- "dsa/u30_extended.py:segment-tree"
```

Segment trees extend to **range updates** with *lazy propagation*: pending updates are stored at a node and pushed to
children only when needed. That version is longer and is worth studying once the basic one is comfortable.

## Sparse table: static ranges, O(1) minimum

If the array never changes, precompute the minimum of every block of length 2ᵏ. Any range is covered by two
(overlapping) such blocks, and overlap doesn't matter for min or max:

```python
--8<-- "dsa/u30_extended.py:sparse-table"
```

## Choosing

| Need | Structure | Build | Query | Update |
| --- | --- | --- | --- | --- |
| Static sums | Prefix sums (8.1) | O(n) | O(1) | O(n) |
| Static min/max | Sparse table | O(n log n) | O(1) | not supported |
| Sums with point updates | Fenwick tree | O(n log n) as written | O(log n) | O(log n) |
| Min/max/any associative op with updates | Segment tree | O(n) | O(log n) | O(log n) |

All three are checked against direct computation over random arrays with random updates.

## Practice

--8<-- "practice-32.1.md"

<div class="done-box" data-lesson="32.1"></div>
