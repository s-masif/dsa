"""LeetCode 2035. Partition Array Into Two Arrays to Minimize Sum Difference (Hard)
https://leetcode.com/problems/partition-array-into-two-arrays-to-minimize-sum-difference/

Explained in lesson 16.3: https://s-masif.github.io/dsa/recursion/meet-in-the-middle/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import bisect


def minimum_difference(nums: list[int]) -> int:
    n = len(nums) // 2
    total = sum(nums)

    def sums_by_count(items):
        """For each k, the sorted sums of all ways to choose exactly k of `items`."""
        by_k = [[] for _ in range(len(items) + 1)]
        for mask in range(1 << len(items)):
            by_k[mask.bit_count()].append(sum(items[j] for j in range(len(items)) if mask >> j & 1))
        return [sorted(set(s)) for s in by_k]

    left, right = sums_by_count(nums[:n]), sums_by_count(nums[n:])
    best = float("inf")
    for k in range(n + 1):                 # k numbers from the left half, n - k from the right half
        partners = right[n - k]
        for a in left[k]:
            # the first array's sum is a + b; we want it as close as possible to total / 2
            want = total / 2 - a
            i = bisect.bisect_left(partners, want)
            for j in (i - 1, i):
                if 0 <= j < len(partners):
                    best = min(best, abs(total - 2 * (a + partners[j])))
    return best


class Solution:
    def minimumDifference(self, nums):
        return minimum_difference(nums=nums)
