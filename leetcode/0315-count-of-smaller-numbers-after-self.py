"""LeetCode 315. Count of Smaller Numbers After Self (Hard)
https://leetcode.com/problems/count-of-smaller-numbers-after-self/

Explained in lesson 15.1: https://s-masif.github.io/dsa/recursion/merge-sort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def count_smaller(nums: list[int]) -> list[int]:
    counts = [0] * len(nums)

    def sort(items):                        # items: (value, original index), returned sorted by value
        if len(items) <= 1:
            return items
        mid = len(items) // 2
        left, right = sort(items[:mid]), sort(items[mid:])
        merged, j = [], 0
        for value, index in left:
            while j < len(right) and right[j][0] < value:
                merged.append(right[j])     # a smaller item from the right half goes first...
                j += 1
            counts[index] += j              # ...and every one taken so far was after this item and smaller
            merged.append((value, index))
        merged.extend(right[j:])
        return merged

    sort(list(zip(nums, range(len(nums)))))
    return counts


class Solution:
    def countSmaller(self, nums):
        return count_smaller(nums=nums)
