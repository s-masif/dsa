"""LeetCode 287. Find the Duplicate Number (Medium)
https://leetcode.com/problems/find-the-duplicate-number/

Explained in lesson 11.2: https://s-masif.github.io/dsa/core/linked-list-techniques/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_duplicate(nums: list[int]) -> int:
    """nums has n + 1 values in 1..n, exactly one value repeated (possibly many times).

    Treat i -> nums[i] as a path; the repeated value is where the path enters a cycle.
    Fast/slow pointers (Floyd) find it in O(n) time and O(1) space without changing nums.
    """
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


class Solution:
    def findDuplicate(self, nums):
        return find_duplicate(nums=nums)
