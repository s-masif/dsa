"""LeetCode 452. Minimum Number of Arrows to Burst Balloons (Medium)
https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Explained in lesson 26.1: https://s-masif.github.io/dsa/dp/greedy/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def find_min_arrow_shots(points: list[list[int]]) -> int:
    arrows, last_shot = 0, float("-inf")
    for start, end in sorted(points, key=lambda p: p[1]):   # by where each balloon ends
        if start > last_shot:              # not burst by the last arrow
            arrows += 1
            last_shot = end                # shoot as far right as possible while still hitting it
    return arrows


class Solution:
    def findMinArrowShots(self, points):
        return find_min_arrow_shots(points=points)
