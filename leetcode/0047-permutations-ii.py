"""LeetCode 47. Permutations II (Medium)
https://leetcode.com/problems/permutations-ii/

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


def permutations_unique(nums: list[int]) -> list[list[int]]:
    """Distinct permutations; the duplicate rule stated in lesson 16.2."""
    nums = sorted(nums)
    result, path, used = [], [], [False] * len(nums)

    def choose() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i] or (i > 0 and nums[i] == nums[i - 1] and not used[i - 1]):
                continue
            used[i] = True
            path.append(nums[i])
            choose()
            path.pop()
            used[i] = False

    choose()
    return result


class Solution:
    def permuteUnique(self, nums):
        return permutations_unique(nums=nums)
