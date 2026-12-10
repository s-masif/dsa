"""LeetCode 46. Permutations (Medium)
https://leetcode.com/problems/permutations/

Explained in lesson 16.2: https://s-masif.github.io/dsa/recursion/backtracking-permutations/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def permutations(nums: list[int]) -> list[list[int]]:
    result, path = [], []
    used = [False] * len(nums)

    def choose() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(x)
            choose()
            path.pop()
            used[i] = False

    choose()
    return result


class Solution:
    def permute(self, nums):
        return permutations(nums=nums)
