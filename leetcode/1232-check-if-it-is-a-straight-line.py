"""LeetCode 1232. Check If It Is a Straight Line (Easy)
https://leetcode.com/problems/check-if-it-is-a-straight-line/

Explained in lesson 34.2: https://s-masif.github.io/dsa/extended/geometry/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def cross(o: list[int], a: list[int], b: list[int]) -> int:
    """Cross product of the vectors o->a and o->b: positive if b is to the left of o->a (anticlockwise turn),
    negative if to the right, 0 if o, a and b are on one line. Integers only, so no rounding errors."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def check_straight_line(coordinates: list[list[int]]) -> bool:
    first, second = coordinates[0], coordinates[1]
    return all(cross(first, second, p) == 0 for p in coordinates[2:])


class Solution:
    def checkStraightLine(self, coordinates):
        return check_straight_line(coordinates=coordinates)
