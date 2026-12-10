"""LeetCode 448. Find All Numbers Disappeared in an Array (Easy)
https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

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


def find_disappeared_numbers(nums: list[int]) -> list[int]:
    cyclic_sort(nums)
    return [i + 1 for i in range(len(nums)) if nums[i] != i + 1]   # an empty seat means its number is missing


class Solution:
    def findDisappearedNumbers(self, nums):
        return find_disappeared_numbers(nums=nums)
