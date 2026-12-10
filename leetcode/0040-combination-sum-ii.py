"""LeetCode 40. Combination Sum II (Medium)
https://leetcode.com/problems/combination-sum-ii/

Explained in lesson 16.2: https://s-masif.github.io/dsa/recursion/backtracking-permutations/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    nums = sorted(candidates)
    out, path = [], []

    def choose(start: int, remaining: int) -> None:
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue              # same value as the previous option at this level: same answers again
            if nums[i] > remaining:
                break                 # sorted, so every later number is too big as well
            path.append(nums[i])
            choose(i + 1, remaining - nums[i])   # i + 1: each number is used at most once
            path.pop()

    choose(0, target)
    return out


class Solution:
    def combinationSum2(self, candidates, target):
        return combination_sum2(candidates=candidates, target=target)
