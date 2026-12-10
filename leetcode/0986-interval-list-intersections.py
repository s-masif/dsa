"""LeetCode 986. Interval List Intersections (Medium)
https://leetcode.com/problems/interval-list-intersections/

Explained in lesson 13.2: https://s-masif.github.io/dsa/core/intervals/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


def interval_intersection(firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:  # noqa: N803
    i = j = 0
    out = []
    while i < len(firstList) and j < len(secondList):
        lo = max(firstList[i][0], secondList[j][0])    # the later start
        hi = min(firstList[i][1], secondList[j][1])    # the earlier end
        if lo <= hi:
            out.append([lo, hi])                       # they overlap on [lo, hi]
        # The interval that ends first can't meet anything else in the other list; move past it.
        if firstList[i][1] < secondList[j][1]:
            i += 1
        else:
            j += 1
    return out


class Solution:
    def intervalIntersection(self, firstList, secondList):
        return interval_intersection(firstList=firstList, secondList=secondList)
