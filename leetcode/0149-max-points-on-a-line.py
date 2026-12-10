"""LeetCode 149. Max Points on a Line (Hard)
https://leetcode.com/problems/max-points-on-a-line/

Explained in lesson 34.2: https://s-masif.github.io/dsa/extended/geometry/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


from collections import Counter
import math


def max_points(points: list[list[int]]) -> int:
    best = 1
    for i, (x1, y1) in enumerate(points):
        directions = Counter()
        for x2, y2 in points[i + 1:]:
            dx, dy = x2 - x1, y2 - y1
            g = math.gcd(dx, dy)                       # points are distinct, so g > 0
            dx, dy = dx // g, dy // g
            if dx < 0 or (dx == 0 and dy < 0):         # (2, 1) and (-2, -1) are the same line
                dx, dy = -dx, -dy
            directions[(dx, dy)] += 1
        if directions:
            best = max(best, 1 + max(directions.values()))
    return best


class Solution:
    def maxPoints(self, points):
        return max_points(points=points)
