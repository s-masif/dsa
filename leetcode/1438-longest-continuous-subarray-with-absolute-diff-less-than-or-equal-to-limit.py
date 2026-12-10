"""LeetCode 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (Medium)
https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/

Explained in lesson 10.4: https://s-masif.github.io/dsa/core/monotonic-deque/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def longest_subarray(nums: list[int], limit: int) -> int:
    highs = deque()   # indices in the window whose values decrease from front to back: front = window maximum
    lows = deque()    # indices whose values increase from front to back: front = window minimum
    left = best = 0
    for right, x in enumerate(nums):
        while highs and nums[highs[-1]] <= x:
            highs.pop()
        highs.append(right)
        while lows and nums[lows[-1]] >= x:
            lows.pop()
        lows.append(right)
        while nums[highs[0]] - nums[lows[0]] > limit:   # window breaks the rule: shrink from the left
            left += 1
            if highs[0] < left:
                highs.popleft()       # the maximum slid out of the window
            if lows[0] < left:
                lows.popleft()        # the minimum slid out of the window
        best = max(best, right - left + 1)
    return best


class Solution:
    def longestSubarray(self, nums, limit):
        return longest_subarray(nums=nums, limit=limit)
