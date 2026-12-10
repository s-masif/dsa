"""LeetCode 593. Valid Square (Medium)
https://leetcode.com/problems/valid-square/

Explained in lesson 34.2: https://s-masif.github.io/dsa/extended/geometry/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import itertools


def valid_square(p1: list[int], p2: list[int], p3: list[int], p4: list[int]) -> bool:
    def dist2(a, b):                                   # squared distance: stays an integer
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    d = sorted(dist2(a, b) for a, b in itertools.combinations([p1, p2, p3, p4], 2))
    # a square has 4 equal positive sides and 2 equal diagonals, each diagonal^2 = 2 * side^2
    return d[0] > 0 and d[0] == d[1] == d[2] == d[3] and d[4] == d[5] == 2 * d[0]


class Solution:
    def validSquare(self, p1, p2, p3, p4):
        return valid_square(p1=p1, p2=p2, p3=p3, p4=p4)
