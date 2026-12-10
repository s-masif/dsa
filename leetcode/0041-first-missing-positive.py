"""LeetCode 41. First Missing Positive (Hard)
https://leetcode.com/problems/first-missing-positive/

Explained in lesson 6.3: https://s-masif.github.io/dsa/core/cyclic-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def cyclic_sort(nums: list[int]) -> None:
    """Put every value v in 1..n at index v - 1, in place. Values outside 1..n and extra copies stay wherever they land."""
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            home = nums[i] - 1                        # compute the target index first (see "Mistakes")
            nums[i], nums[home] = nums[home], nums[i]


def first_missing_positive(nums: list[int]) -> int:
    cyclic_sort(nums)              # 1..n go to their seats; zeros, negatives and big values are ignored
    for i, v in enumerate(nums):
        if v != i + 1:
            return i + 1
    return len(nums) + 1           # every seat filled: 1..n are all present


class Solution:
    def firstMissingPositive(self, nums):
        return first_missing_positive(nums=nums)
