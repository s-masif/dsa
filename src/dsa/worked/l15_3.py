"""Lesson 15.3 worked problems: quicksort and quickselect."""
import random
from collections import Counter

from dsa.u15_sorting import kth_smallest
from dsa.worked import lc


# --8<-- [start:lc215]
def find_kth_largest(nums: list[int], k: int) -> int:
    return kth_smallest(nums, len(nums) - k + 1)   # the k-th largest is the (n - k + 1)-th smallest
# --8<-- [end:lc215]


def _gen_kth(rng):
    nums = [rng.randint(-9, 9) for _ in range(rng.randint(1, 12))]
    return {"nums": nums, "k": rng.randint(1, len(nums))}


lc(215, brute=lambda nums, k: sorted(nums, reverse=True)[k - 1], gen=_gen_kth)(find_kth_largest)


# --8<-- [start:lc973]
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
# --8<-- [end:lc973]


def _closest_ok(answer, points, k):
    def d(p):
        return p[0] ** 2 + p[1] ** 2
    if len(answer) != k or Counter(map(tuple, answer)) - Counter(map(tuple, points)):
        return False
    rest = Counter(map(tuple, points)) - Counter(map(tuple, answer))
    return all(d(q) >= max(map(d, answer)) for q in rest)


def _gen_points(rng):
    pts = [[rng.randint(-5, 5), rng.randint(-5, 5)] for _ in range(rng.randint(1, 9))]
    return {"points": pts, "k": rng.randint(1, len(pts))}


lc(973, compare="valid", brute=_closest_ok, gen=_gen_points)(k_closest)
