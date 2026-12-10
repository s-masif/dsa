"""LeetCode 215. Kth Largest Element in an Array (Medium)
https://leetcode.com/problems/kth-largest-element-in-an-array/

Explained in lesson 15.3: https://s-masif.github.io/dsa/recursion/quicksort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import random


def partition(a: list, lo: int, hi: int) -> int:
    """Lomuto partition of a[lo..hi] around a[hi]. Returns the pivot's final index.

    Afterwards every item left of p is < pivot and every item right of p is >= pivot.
    """
    pivot = a[hi]
    boundary = lo  # a[lo:boundary] holds items smaller than pivot
    for k in range(lo, hi):
        if a[k] < pivot:
            a[boundary], a[k] = a[k], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]  # pivot goes between the two parts
    return boundary


def kth_smallest(nums: list, k: int, rng=random) -> int:
    """k-th smallest value (k = 1 is the minimum). Expected O(n)."""
    a = nums[:]
    lo, hi, target = 0, len(a) - 1, k - 1
    while True:
        r = rng.randint(lo, hi)
        a[r], a[hi] = a[hi], a[r]
        p = partition(a, lo, hi)
        if p == target:
            return a[p]
        if p < target:
            lo = p + 1  # the answer is in the right part only
        else:
            hi = p - 1


def find_kth_largest(nums: list[int], k: int) -> int:
    return kth_smallest(nums, len(nums) - k + 1)   # the k-th largest is the (n - k + 1)-th smallest


class Solution:
    def findKthLargest(self, nums, k):
        return find_kth_largest(nums=nums, k=k)
