"""LeetCode 1649. Create Sorted Array through Instructions (Hard)
https://leetcode.com/problems/create-sorted-array-through-instructions/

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


def create_sorted_array(instructions: list[int]) -> int:
    counts = Fenwick(max(instructions) + 1)       # counts of each value inserted so far
    cost = 0
    for inserted, x in enumerate(instructions):
        smaller = counts.prefix_sum(x)            # values 0..x-1
        larger = inserted - counts.prefix_sum(x + 1)   # everything inserted minus values 0..x
        cost += min(smaller, larger)
        counts.add(x, 1)
    return cost % (10**9 + 7)


class Solution:
    def createSortedArray(self, instructions):
        return create_sorted_array(instructions=instructions)
