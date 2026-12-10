"""LeetCode 88. Merge Sorted Array (Easy)
https://leetcode.com/problems/merge-sorted-array/

Explained in lesson 15.1: https://s-masif.github.io/dsa/recursion/merge-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def merge_into(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    write = m + n - 1                 # fill nums1 from the back, where the free space is
    i, j = m - 1, n - 1               # last real item of each list
    while j >= 0:                     # once nums2 is used up, the rest of nums1 is already in place
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[write] = nums1[i]
            i -= 1
        else:
            nums1[write] = nums2[j]
            j -= 1
        write -= 1


class Solution:
    def merge(self, nums1, m, nums2, n):
        return merge_into(nums1=nums1, m=m, nums2=nums2, n=n)
