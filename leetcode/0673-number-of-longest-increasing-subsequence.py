"""LeetCode 673. Number of Longest Increasing Subsequence (Medium)
https://leetcode.com/problems/number-of-longest-increasing-subsequence/

Explained in lesson 28.3: https://s-masif.github.io/dsa/dp/lis/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_number_of_lis(nums: list[int]) -> int:
    n = len(nums)
    length = [1] * n          # length[i]: longest increasing subsequence ending at i
    count = [1] * n           # count[i]: how many subsequences have that length and end at i
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if length[j] + 1 > length[i]:
                    length[i], count[i] = length[j] + 1, count[j]   # a longer one: start counting again
                elif length[j] + 1 == length[i]:
                    count[i] += count[j]                            # another way to reach the same length
    longest = max(length)
    return sum(c for l, c in zip(length, count) if l == longest)


class Solution:
    def findNumberOfLIS(self, nums):
        return find_number_of_lis(nums=nums)
