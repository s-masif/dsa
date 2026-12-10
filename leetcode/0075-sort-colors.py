"""LeetCode 75. Sort Colors (Medium)
https://leetcode.com/problems/sort-colors/

Explained in lesson 6.2: https://s-masif.github.io/dsa/core/two-pointers-same-direction/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def sort_colors(nums: list[int]) -> None:
    low, mid, high = 0, 0, len(nums) - 1
    # nums[:low] are 0s, nums[low:mid] are 1s, nums[mid:high + 1] not looked at yet, nums[high + 1:] are 2s.
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1  # don't move mid: the value swapped in hasn't been looked at


class Solution:
    def sortColors(self, nums):
        return sort_colors(nums=nums)
