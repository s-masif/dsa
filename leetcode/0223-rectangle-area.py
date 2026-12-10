"""LeetCode 223. Rectangle Area (Medium)
https://leetcode.com/problems/rectangle-area/

Explained in lesson 34.2: https://s-masif.github.io/dsa/extended/geometry/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def compute_area(ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
    area_a = (ax2 - ax1) * (ay2 - ay1)
    area_b = (bx2 - bx1) * (by2 - by1)
    width = max(0, min(ax2, bx2) - max(ax1, bx1))     # the overlap is itself a rectangle (maybe empty)
    height = max(0, min(ay2, by2) - max(ay1, by1))
    return area_a + area_b - width * height           # counted twice, so subtract once


class Solution:
    def computeArea(self, ax1, ay1, ax2, ay2, bx1, by1, bx2, by2):
        return compute_area(ax1=ax1, ay1=ay1, ax2=ax2, ay2=ay2, bx1=bx1, by1=by1, bx2=bx2, by2=by2)
