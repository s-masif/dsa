"""LeetCode 84. Largest Rectangle in Histogram (Hard)
https://leetcode.com/problems/largest-rectangle-in-histogram/

Explained in lesson 10.3: https://s-masif.github.io/dsa/core/monotonic-stack/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def largest_rectangle(heights: list[int]) -> int:
    best = 0
    stack = []  # indices with increasing heights
    for i, h in enumerate(heights + [0]):  # the final 0 empties the stack
        while stack and heights[stack[-1]] >= h:
            j = stack.pop()
            left = stack[-1] + 1 if stack else 0  # bar j extends left to here
            best = max(best, heights[j] * (i - left))  # ...and right up to i - 1
        stack.append(i)
    return best


class Solution:
    def largestRectangleArea(self, heights):
        return largest_rectangle(heights=heights)
