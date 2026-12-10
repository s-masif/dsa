"""LeetCode 189. Rotate Array (Medium)
https://leetcode.com/problems/rotate-array/

Explained in lesson 4.1: https://s-masif.github.io/dsa/core/arrays/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def rotate(nums: list[int], k: int) -> None:
    def reverse(i: int, j: int) -> None:
        while i < j:
            nums[i], nums[j] = nums[j], nums[i]
            i, j = i + 1, j - 1

    n = len(nums)
    k %= n                 # rotating by n changes nothing, so only k mod n matters
    reverse(0, n - 1)      # [1,2,3,4,5,6,7] -> [7,6,5,4,3,2,1]
    reverse(0, k - 1)      # first k back in order:  [5,6,7,4,3,2,1]
    reverse(k, n - 1)      # the rest back in order: [5,6,7,1,2,3,4]


class Solution:
    def rotate(self, nums, k):
        return rotate(nums=nums, k=k)
