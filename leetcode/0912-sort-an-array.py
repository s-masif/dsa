"""LeetCode 912. Sort an Array (Medium)
https://leetcode.com/problems/sort-an-array/

Explained in lesson 15.1: https://s-masif.github.io/dsa/recursion/merge-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def merge(left: list, right: list) -> list:
    """Merge two sorted lists into one sorted list."""
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps equal items in order: stable
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])  # at most one of these is non-empty
    out.extend(right[j:])
    return out


def merge_sort(items: list) -> list:
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))


def sort_array(nums: list[int]) -> list[int]:
    return merge_sort(nums)


class Solution:
    def sortArray(self, nums):
        return sort_array(nums=nums)
