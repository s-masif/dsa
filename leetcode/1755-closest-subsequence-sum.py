"""LeetCode 1755. Closest Subsequence Sum (Hard)
https://leetcode.com/problems/closest-subsequence-sum/

Explained in lesson 16.3: https://s-masif.github.io/dsa/recursion/meet-in-the-middle/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import bisect


def subset_sums(items: list[int]) -> list[int]:
    """All 2^len(items) subset sums (with repeats), built by doubling: each new item either stays out or goes in."""
    sums = [0]
    for x in items:
        sums += [s + x for s in sums]
    return sums


def min_abs_difference(nums: list[int], goal: int) -> int:
    half = len(nums) // 2
    left = subset_sums(nums[:half])
    right = sorted(set(subset_sums(nums[half:])))
    best = abs(goal)                                   # the empty subsequence
    for a in left:
        want = goal - a                                # the best partner from the right half is near `want`
        i = bisect.bisect_left(right, want)
        if i < len(right):
            best = min(best, right[i] - want)          # the smallest right sum >= want
        if i > 0:
            best = min(best, want - right[i - 1])      # the largest right sum < want
        if best == 0:
            break
    return best


class Solution:
    def minAbsDifference(self, nums, goal):
        return min_abs_difference(nums=nums, goal=goal)
