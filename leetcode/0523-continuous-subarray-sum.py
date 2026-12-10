"""LeetCode 523. Continuous Subarray Sum (Medium)
https://leetcode.com/problems/continuous-subarray-sum/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def check_subarray_sum(nums: list[int], k: int) -> bool:
    first_at = {0: -1}                       # remainder of a prefix sum -> earliest index where it appeared
    running = 0
    for i, x in enumerate(nums):
        running = (running + x) % k
        if running in first_at:
            if i - first_at[running] >= 2:   # same remainder twice: the part between sums to a multiple of k
                return True
        else:
            first_at[running] = i            # keep only the earliest, to make the subarray as long as possible
    return False


class Solution:
    def checkSubarraySum(self, nums, k):
        return check_subarray_sum(nums=nums, k=k)
