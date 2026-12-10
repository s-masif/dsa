"""LeetCode 377. Combination Sum IV (Medium)
https://leetcode.com/problems/combination-sum-iv/

Explained in lesson 27.3: https://s-masif.github.io/dsa/dp/dp-1d/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def combination_sum4(nums: list[int], target: int) -> int:
    ways = [1] + [0] * target              # ways[t] = ordered sequences adding up to t; ways[0] = 1 (the empty one)
    for t in range(1, target + 1):         # totals on the outside: order matters, so 1+2 and 2+1 both count
        for x in nums:
            if x <= t:
                ways[t] += ways[t - x]     # sequences whose LAST number is x
    return ways[target]


class Solution:
    def combinationSum4(self, nums, target):
        return combination_sum4(nums=nums, target=target)
