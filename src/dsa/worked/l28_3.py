"""Lesson 28.3 worked problems: longest increasing subsequence."""
import itertools
from bisect import bisect_left

from dsa.u26_greedy_dp import lis
from dsa.worked import lc


def _increasing_subsequences(nums):
    for r in range(1, len(nums) + 1):
        for idx in itertools.combinations(range(len(nums)), r):
            if all(nums[a] < nums[b] for a, b in itertools.pairwise(idx)):
                yield idx


lc(300, brute=lambda nums: max(len(s) for s in _increasing_subsequences(nums)),
   gen=lambda rng: {"nums": [rng.randint(0, 9) for _ in range(rng.randint(1, 9))]})(lis)


# --8<-- [start:lc673]
def find_number_of_lis(nums: list[int]) -> int:
    n = len(nums)
    length = [1] * n          # length[i]: longest increasing subsequence ending at i
    count = [1] * n           # count[i]: how many subsequences have that length and end at i
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if length[j] + 1 > length[i]:
                    length[i], count[i] = length[j] + 1, count[j]   # a longer one: start counting again
                elif length[j] + 1 == length[i]:
                    count[i] += count[j]                            # another way to reach the same length
    longest = max(length)
    return sum(c for l, c in zip(length, count) if l == longest)
# --8<-- [end:lc673]


def _count_lis_brute(nums):
    subs = list(_increasing_subsequences(nums))
    longest = max(len(s) for s in subs)
    return sum(len(s) == longest for s in subs)


lc(673, brute=_count_lis_brute,
   gen=lambda rng: {"nums": [rng.randint(0, 5) for _ in range(rng.randint(1, 9))]})(find_number_of_lis)


# --8<-- [start:lc354]
def max_envelopes(envelopes: list[list[int]]) -> int:
    # Sort by width; for equal widths put the taller first, so two of them can never both be chosen.
    order = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    tails = []                # the LIS of the heights, with the O(n log n) method
    for _, h in order:
        k = bisect_left(tails, h)
        tails[k:k + 1] = [h]
    return len(tails)
# --8<-- [end:lc354]


def _dolls_brute(envelopes):
    best = 1
    for r in range(2, len(envelopes) + 1):
        for perm in itertools.permutations(envelopes, r):
            if all(a[0] < b[0] and a[1] < b[1] for a, b in itertools.pairwise(perm)):
                best = r
                break
    return best


lc(354, brute=_dolls_brute, trials=150,
   gen=lambda rng: {"envelopes": [[rng.randint(1, 5), rng.randint(1, 5)] for _ in range(rng.randint(1, 6))]}
   )(max_envelopes)
