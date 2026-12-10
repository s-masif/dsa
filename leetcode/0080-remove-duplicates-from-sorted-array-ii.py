"""LeetCode 80. Remove Duplicates from Sorted Array II (Medium)
https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Explained in lesson 6.2: https://s-masif.github.io/dsa/core/two-pointers-same-direction/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def remove_duplicates_keep_two(nums: list[int]) -> int:
    write = 0
    for read in range(len(nums)):
        # Keep it unless the two values already kept just before `write` are both equal to it.
        if write < 2 or nums[read] != nums[write - 2]:
            nums[write] = nums[read]
            write += 1
    return write


class Solution:
    def removeDuplicates(self, nums):
        return remove_duplicates_keep_two(nums=nums)
