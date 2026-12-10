"""LeetCode 398. Random Pick Index (Medium)
https://leetcode.com/problems/random-pick-index/

Explained in lesson 34.1: https://s-masif.github.io/dsa/extended/number-theory-randomness/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import random


class Solution398:
    def __init__(self, nums: list[int], rng=random) -> None:
        self.nums, self.rng = nums, rng

    def pick(self, target: int) -> int:
        chosen, seen = -1, 0
        for i, x in enumerate(self.nums):
            if x == target:               # reservoir sampling over the positions holding target
                seen += 1
                if self.rng.randrange(seen) == 0:
                    chosen = i
        return chosen


Solution = Solution398
