"""LeetCode 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold (Medium)
https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/

Explained in lesson 7.1: https://s-masif.github.io/dsa/core/sliding-window-fixed/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def num_of_subarrays(arr: list[int], k: int, threshold: int) -> int:
    need = threshold * k  # average >= threshold  <=>  sum >= threshold * k, with no division
    window = sum(arr[:k])
    count = 1 if window >= need else 0
    for right in range(k, len(arr)):
        window += arr[right] - arr[right - k]
        if window >= need:
            count += 1
    return count


class Solution:
    def numOfSubarrays(self, arr, k, threshold):
        return num_of_subarrays(arr=arr, k=k, threshold=threshold)
