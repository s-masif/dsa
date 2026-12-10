"""LeetCode 973. K Closest Points to Origin (Medium)
https://leetcode.com/problems/k-closest-points-to-origin/

Explained in lesson 15.3: https://s-masif.github.io/dsa/recursion/quicksort/
Generated from the handbook's tested code by tools/make_judge_ready.py. Paste the whole file into LeetCode.
"""


import random


def k_closest(points: list[list[int]], k: int, rng=random) -> list[list[int]]:
    def dist(p):
        return p[0] * p[0] + p[1] * p[1]    # squared distance: same order as the real distance, no square root

    pts = points[:]
    lo, hi = 0, len(pts) - 1
    while lo < hi:
        r = rng.randint(lo, hi)
        pts[r], pts[hi] = pts[hi], pts[r]   # random pivot to the end
        pivot, boundary = dist(pts[hi]), lo
        for i in range(lo, hi):             # partition by distance (lesson 15.3's Lomuto scheme)
            if dist(pts[i]) < pivot:
                pts[boundary], pts[i] = pts[i], pts[boundary]
                boundary += 1
        pts[boundary], pts[hi] = pts[hi], pts[boundary]
        if boundary == k - 1:
            break                           # the k closest are exactly pts[:k]
        if boundary < k - 1:
            lo = boundary + 1
        else:
            hi = boundary - 1
    return pts[:k]


class Solution:
    def kClosest(self, points, k):
        return k_closest(points=points, k=k)
