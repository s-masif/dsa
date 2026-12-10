"""LeetCode 42. Trapping Rain Water (Hard)
https://leetcode.com/problems/trapping-rain-water/

Explained in lesson 6.1: https://s-masif.github.io/dsa/core/two-pointers-ends/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0  # tallest bar seen so far from each side
    water = 0
    while left < right:
        if height[left] < height[right]:
            # The right side has a bar at least this tall, so the left wall decides the level here.
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


class Solution:
    def trap(self, height):
        return trap(height=height)
