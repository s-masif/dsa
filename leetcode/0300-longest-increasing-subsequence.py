"""LeetCode 300. Longest Increasing Subsequence (Medium)
https://leetcode.com/problems/longest-increasing-subsequence/

Explained in lesson 28.3: https://s-masif.github.io/dsa/dp/lis/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from _bisect import bisect_left


def lis(nums: list[int]) -> int:
    tails = []  # tails[k] = smallest possible last value of an increasing subsequence of length k + 1
    for x in nums:
        k = bisect_left(tails, x)  # first tail >= x
        if k == len(tails):
            tails.append(x)  # x extends the longest subsequence
        else:
            tails[k] = x  # x is a smaller ending for length k + 1
    return len(tails)


class Solution:
    def lengthOfLIS(self, nums):
        return lis(nums=nums)
