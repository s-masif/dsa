"""LeetCode 167. Two Sum II - Input Array Is Sorted (Medium)
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Explained in lesson 6.1: https://s-masif.github.io/dsa/core/two-pointers-ends/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]  # the problem counts positions from 1
        if total < target:
            left += 1   # numbers[left] is too small even with the largest partner
        else:
            right -= 1  # numbers[right] is too large even with the smallest partner
    return []  # not reached: the problem promises an answer


class Solution:
    def twoSum(self, numbers, target):
        return two_sum_sorted(numbers=numbers, target=target)
