"""LeetCode 560. Subarray Sum Equals K (Medium)
https://leetcode.com/problems/subarray-sum-equals-k/

Explained in lesson 8.2: https://s-masif.github.io/dsa/core/prefix-sums-hash-map/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import defaultdict


def count_subarrays_with_sum(nums: list[int], k: int) -> int:
    """Number of contiguous subarrays summing to k. Works with negative numbers."""
    seen = defaultdict(int)  # prefix sum value -> how many times seen so far
    seen[0] = 1  # the empty prefix
    total = count = 0
    for x in nums:
        total += x  # prefix sum ending here
        count += seen[total - k]  # earlier prefixes that leave exactly k
        seen[total] += 1
    return count


class Solution:
    def subarraySum(self, nums, k):
        return count_subarrays_with_sum(nums=nums, k=k)
