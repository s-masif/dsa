"""LeetCode 1004. Max Consecutive Ones III (Medium)
https://leetcode.com/problems/max-consecutive-ones-iii/

Explained in lesson 7.2: https://s-masif.github.io/dsa/core/sliding-window-variable/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def longest_ones(nums: list[int], k: int) -> int:
    left = zeros = best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > k:          # too many zeros to flip: shrink from the left
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


class Solution:
    def longestOnes(self, nums, k):
        return longest_ones(nums=nums, k=k)
