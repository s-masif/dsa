"""LeetCode 1122. Relative Sort Array (Easy)
https://leetcode.com/problems/relative-sort-array/

Explained in lesson 15.4: https://s-masif.github.io/dsa/recursion/counting-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def relative_sort_array(arr1: list[int], arr2: list[int]) -> list[int]:
    counts = [0] * 1001                  # the problem promises values from 0 to 1000
    for x in arr1:
        counts[x] += 1
    out = []
    for x in arr2:                       # first the values of arr2, in arr2's order
        out.extend([x] * counts[x])
        counts[x] = 0
    for x in range(1001):                # then everything else, in increasing order
        out.extend([x] * counts[x])
    return out


class Solution:
    def relativeSortArray(self, arr1, arr2):
        return relative_sort_array(arr1=arr1, arr2=arr2)
