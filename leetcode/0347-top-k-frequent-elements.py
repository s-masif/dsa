"""LeetCode 347. Top K Frequent Elements (Medium)
https://leetcode.com/problems/top-k-frequent-elements/

Explained in lesson 5.2: https://s-masif.github.io/dsa/core/counting/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    counts = Counter(nums)
    # bucket[c] holds the values that occur exactly c times
    bucket = [[] for _ in range(len(nums) + 1)]
    for value, c in counts.items():
        bucket[c].append(value)
    result = []
    for c in range(len(nums), 0, -1):  # highest counts first
        for value in bucket[c]:
            result.append(value)
            if len(result) == k:
                return result
    return result


class Solution:
    def topKFrequent(self, nums, k):
        return top_k_frequent(nums=nums, k=k)
