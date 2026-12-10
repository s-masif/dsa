"""LeetCode 528. Random Pick with Weight (Medium)
https://leetcode.com/problems/random-pick-with-weight/

Explained in lesson 34.1: https://s-masif.github.io/dsa/extended/number-theory-randomness/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from _bisect import bisect_right
from itertools import accumulate
import random


class WeightedPicker:
    """Pick index i with probability weights[i] / sum(weights), in O(log n) per pick."""

    def __init__(self, weights: list[int], rng=random) -> None:
        self.totals = list(accumulate(weights))  # prefix sums
        self.rng = rng

    def pick(self) -> int:
        target = self.rng.randrange(self.totals[-1])  # 0 .. total - 1
        return bisect_right(self.totals, target)  # first prefix total > target


class Solution528:
    def __init__(self, w: list[int], rng=random) -> None:
        self.picker = WeightedPicker(w, rng)   # prefix sums + binary search, from the lesson

    def pick_index(self) -> int:
        return self.picker.pick()


Solution528.pickIndex = Solution528.pick_index
Solution = Solution528
