"""LeetCode 307. Range Sum Query - Mutable (Medium)
https://leetcode.com/problems/range-sum-query-mutable/

Explained in lesson 32.1: https://s-masif.github.io/dsa/extended/range-queries/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


class Fenwick:
    """Point updates and prefix sums in O(log n). Positions are 0-based outside, 1-based inside."""

    def __init__(self, n: int) -> None:
        self.tree = [0] * (n + 1)

    def add(self, i: int, delta: int) -> None:
        i += 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i  # move to the next node responsible for i

    def prefix_sum(self, i: int) -> int:
        """Sum of positions 0..i-1."""
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i  # drop the lowest set bit
        return total

    def range_sum(self, left: int, right: int) -> int:
        """Sum of positions left..right inclusive."""
        return self.prefix_sum(right + 1) - self.prefix_sum(left)


class NumArray:
    def __init__(self, nums: list[int]) -> None:
        self.values = nums[:]
        self.tree = Fenwick(len(nums))
        for i, x in enumerate(nums):
            self.tree.add(i, x)

    def update(self, index: int, val: int) -> None:
        self.tree.add(index, val - self.values[index])   # a Fenwick tree stores changes, so add the difference
        self.values[index] = val

    def sum_range(self, left: int, right: int) -> int:
        return self.tree.range_sum(left, right)


NumArray.sumRange = NumArray.sum_range
