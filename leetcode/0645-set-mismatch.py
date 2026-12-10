"""LeetCode 645. Set Mismatch (Easy)
https://leetcode.com/problems/set-mismatch/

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


def find_error_nums(nums: list[int]) -> list[int]:
    cyclic_sort(nums)
    for i, v in enumerate(nums):
        if v != i + 1:            # seat i belongs to i + 1, who is missing; the extra copy v is sitting in it
            return [v, i + 1]
    return []                     # can't happen: the problem promises one mismatch


class Solution:
    def findErrorNums(self, nums):
        return find_error_nums(nums=nums)
