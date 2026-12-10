"""LeetCode 740. Delete and Earn (Medium)
https://leetcode.com/problems/delete-and-earn/

Explained in lesson 27.2: https://s-masif.github.io/dsa/dp/tabulation/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def delete_and_earn(nums: list[int]) -> int:
    top = max(nums)
    points = [0] * (top + 1)
    for x in nums:
        points[x] += x                  # taking value x once means taking every copy of it
    # Taking x forbids x - 1 and x + 1: house robber on the list points[0..top].
    skip = take = 0                     # best so far without / with the previous value taken
    for v in range(top + 1):
        skip, take = max(skip, take), skip + points[v]
    return max(skip, take)


class Solution:
    def deleteAndEarn(self, nums):
        return delete_and_earn(nums=nums)
