"""Lesson 16.3 worked problems: meet in the middle."""
import bisect
import itertools

from dsa.worked import lc


# --8<-- [start:subset-sums]
def subset_sums(items: list[int]) -> list[int]:
    """All 2^len(items) subset sums (with repeats), built by doubling: each new item either stays out or goes in."""
    sums = [0]
    for x in items:
        sums += [s + x for s in sums]
    return sums
# --8<-- [end:subset-sums]


# --8<-- [start:lc1755]
def min_abs_difference(nums: list[int], goal: int) -> int:
    half = len(nums) // 2
    left = subset_sums(nums[:half])
    right = sorted(set(subset_sums(nums[half:])))
    best = abs(goal)                                   # the empty subsequence
    for a in left:
        want = goal - a                                # the best partner from the right half is near `want`
        i = bisect.bisect_left(right, want)
        if i < len(right):
            best = min(best, right[i] - want)          # the smallest right sum >= want
        if i > 0:
            best = min(best, want - right[i - 1])      # the largest right sum < want
        if best == 0:
            break
    return best
# --8<-- [end:lc1755]


def _closest_brute(nums, goal):
    return min(abs(goal - sum(c)) for r in range(len(nums) + 1) for c in itertools.combinations(nums, r))


lc(1755, brute=_closest_brute,
   gen=lambda rng: {"nums": [rng.randint(-20, 20) for _ in range(rng.randint(1, 10))],
                    "goal": rng.randint(-60, 60)})(min_abs_difference)


# --8<-- [start:lc2035]
def minimum_difference(nums: list[int]) -> int:
    n = len(nums) // 2
    total = sum(nums)

    def sums_by_count(items):
        """For each k, the sorted sums of all ways to choose exactly k of `items`."""
        by_k = [[] for _ in range(len(items) + 1)]
        for mask in range(1 << len(items)):
            by_k[mask.bit_count()].append(sum(items[j] for j in range(len(items)) if mask >> j & 1))
        return [sorted(set(s)) for s in by_k]

    left, right = sums_by_count(nums[:n]), sums_by_count(nums[n:])
    best = float("inf")
    for k in range(n + 1):                 # k numbers from the left half, n - k from the right half
        partners = right[n - k]
        for a in left[k]:
            # the first array's sum is a + b; we want it as close as possible to total / 2
            want = total / 2 - a
            i = bisect.bisect_left(partners, want)
            for j in (i - 1, i):
                if 0 <= j < len(partners):
                    best = min(best, abs(total - 2 * (a + partners[j])))
    return best
# --8<-- [end:lc2035]


def _partition_brute(nums):
    total, n = sum(nums), len(nums) // 2
    return min(abs(total - 2 * sum(c)) for c in itertools.combinations(nums, n))


lc(2035, brute=_partition_brute,
   gen=lambda rng: {"nums": [rng.randint(-30, 30) for _ in range(2 * rng.randint(1, 5))]})(minimum_difference)
