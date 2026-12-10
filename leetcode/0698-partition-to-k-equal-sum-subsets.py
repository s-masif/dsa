"""LeetCode 698. Partition to K Equal Sum Subsets (Medium)
https://leetcode.com/problems/partition-to-k-equal-sum-subsets/

Explained in lesson 36.5: https://s-masif.github.io/dsa/interview/more-mocks/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def can_partition_k_subsets(nums: list[int], k: int) -> bool:
    total = sum(nums)
    if total % k:
        return False
    goal = total // k
    nums = sorted(nums, reverse=True)        # big numbers first: dead ends show up sooner
    if nums[0] > goal:
        return False
    buckets = [0] * k

    def place(i: int) -> bool:
        if i == len(nums):
            return True                      # every number placed, no bucket over the goal: all equal the goal
        tried = set()
        for b in range(k):
            if buckets[b] + nums[i] > goal or buckets[b] in tried:
                continue                     # too full, or same as a bucket already tried: same outcome
            tried.add(buckets[b])
            buckets[b] += nums[i]
            if place(i + 1):
                return True
            buckets[b] -= nums[i]
        return False
    return place(0)


class Solution:
    def canPartitionKSubsets(self, nums, k):
        return can_partition_k_subsets(nums=nums, k=k)
