"""LeetCode 503. Next Greater Element II (Medium)
https://leetcode.com/problems/next-greater-element-ii/

Explained in lesson 10.3: https://s-masif.github.io/dsa/core/monotonic-stack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def next_greater_elements(nums: list[int]) -> list[int]:
    n = len(nums)
    answer = [-1] * n
    stack = []                        # indices still waiting for a larger value
    for step in range(2 * n):         # walk round the circle twice
        i = step % n
        while stack and nums[stack[-1]] < nums[i]:
            answer[stack.pop()] = nums[i]
        if step < n:
            stack.append(i)           # each index waits only once; the second lap only answers
    return answer


class Solution:
    def nextGreaterElements(self, nums):
        return next_greater_elements(nums=nums)
