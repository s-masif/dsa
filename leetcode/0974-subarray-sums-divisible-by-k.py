"""LeetCode 974. Subarray Sums Divisible by K (Medium)
https://leetcode.com/problems/subarray-sums-divisible-by-k/

Explained in lesson 8.2: https://s-masif.github.io/dsa/core/prefix-sums-hash-map/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def subarrays_div_by_k(nums: list[int], k: int) -> int:
    seen = {0: 1}                 # remainder of a prefix sum -> how many prefixes had it
    total = count = 0
    for x in nums:
        total = (total + x) % k   # Python's % is never negative for positive k
        count += seen.get(total, 0)
        seen[total] = seen.get(total, 0) + 1
    return count


class Solution:
    def subarraysDivByK(self, nums, k):
        return subarrays_div_by_k(nums=nums, k=k)
