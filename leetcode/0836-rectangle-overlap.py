"""LeetCode 836. Rectangle Overlap (Easy)
https://leetcode.com/problems/rectangle-overlap/

Explained in lesson 34.2: https://s-masif.github.io/dsa/extended/geometry/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def is_rectangle_overlap(rec1: list[int], rec2: list[int]) -> bool:
    ax1, ay1, ax2, ay2 = rec1
    bx1, by1, bx2, by2 = rec2
    # Overlap with positive area needs overlap on the x axis AND on the y axis.
    # Touching edges (equality) give zero area, so the tests are strict.
    return max(ax1, bx1) < min(ax2, bx2) and max(ay1, by1) < min(ay2, by2)


class Solution:
    def isRectangleOverlap(self, rec1, rec2):
        return is_rectangle_overlap(rec1=rec1, rec2=rec2)
