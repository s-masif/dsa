"""LeetCode 239. Sliding Window Maximum (Hard)
https://leetcode.com/problems/sliding-window-maximum/

Explained in lesson 10.4: https://s-masif.github.io/dsa/core/monotonic-deque/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import deque


def window_maximums(nums: list[int], k: int) -> list[int]:
    """Maximum of every window of size k."""
    dq = deque()  # indices; their values decrease from front to back
    result = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()  # smaller values can never be a maximum again
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()  # the front has slid out of the window
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


class Solution:
    def maxSlidingWindow(self, nums, k):
        return window_maximums(nums=nums, k=k)
