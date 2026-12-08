"""Lesson 27.2 worked problems: from memoization to tables."""
import itertools

from dsa.u26_greedy_dp import rob
from dsa.worked import lc


def _no_neighbours_brute(values, circular):
    n, best = len(values), 0
    for mask in range(1 << n):
        chosen = [i for i in range(n) if mask >> i & 1]
        if any(b - a == 1 for a, b in itertools.pairwise(chosen)):
            continue
        if circular and n > 1 and 0 in chosen and n - 1 in chosen:
            continue
        best = max(best, sum(values[i] for i in chosen))
    return best


# --8<-- [start:lc213]
def rob_circle(nums: list[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    # The first and last houses are neighbours, so at most one of them is robbed:
    # either leave out the last house, or leave out the first, and solve each as a straight row.
    return max(rob(nums[:-1]), rob(nums[1:]))
# --8<-- [end:lc213]


lc(213, brute=lambda nums: _no_neighbours_brute(nums, circular=True),
   gen=lambda rng: {"nums": [rng.randint(0, 9) for _ in range(rng.randint(1, 10))]})(rob_circle)


# --8<-- [start:lc740]
def delete_and_earn(nums: list[int]) -> int:
    top = max(nums)
    points = [0] * (top + 1)
    for x in nums:
        points[x] += x                  # taking value x once means taking every copy of it
    # Taking x forbids x - 1 and x + 1: house robber on the list points[0..top].
    skip = take = 0                     # best so far without / with the previous value taken
    for v in range(top + 1):
        skip, take = max(skip, take), skip + points[v]
    return max(skip, take)
# --8<-- [end:lc740]


def _earn_brute(nums):
    values = sorted(set(nums))
    best = 0
    for mask in range(1 << len(values)):
        chosen = [values[i] for i in range(len(values)) if mask >> i & 1]
        if any(b - a == 1 for a, b in itertools.pairwise(chosen)):
            continue
        best = max(best, sum(x * nums.count(x) for x in chosen))
    return best


lc(740, brute=_earn_brute,
   gen=lambda rng: {"nums": [rng.randint(1, 8) for _ in range(rng.randint(1, 10))]})(delete_and_earn)
