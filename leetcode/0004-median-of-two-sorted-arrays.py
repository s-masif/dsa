"""LeetCode 4. Median of Two Sorted Arrays (Hard)
https://leetcode.com/problems/median-of-two-sorted-arrays/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)   # binary-search the shorter one
    m, n = len(a), len(b)
    half = (m + n + 1) // 2                  # how many items go in the left half altogether
    lo, hi = 0, m
    while True:
        i = (lo + hi) // 2                   # take i items from a and half - i from b for the left half
        j = half - i
        a_left = a[i - 1] if i > 0 else float("-inf")
        a_right = a[i] if i < m else float("inf")
        b_left = b[j - 1] if j > 0 else float("-inf")
        b_right = b[j] if j < n else float("inf")
        if a_left > b_right:
            hi = i - 1                       # took too many from a
        elif b_left > a_right:
            lo = i + 1                       # took too few from a
        else:                                # every left item <= every right item: a valid split
            if (m + n) % 2:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2


class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        return find_median_sorted_arrays(nums1=nums1, nums2=nums2)
